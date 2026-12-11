import threading
import math

class Tracker:
    def __init__(self):
        self.stop = threading.Event()
        self.sample = None
        self.status = 'Starting camera'
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def _run(self):
        cap = None
        try:
            import cv2
            import mediapipe as mp
            cap = cv2.VideoCapture(0)
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            if not cap.isOpened():
                self.status = 'Camera unavailable'
                return
            with mp.solutions.hands.Hands(max_num_hands=2, model_complexity=0,
                    min_detection_confidence=.6, min_tracking_confidence=.6) as hands:
                self.status = 'Camera ready'
                while not self.stop.is_set():
                    ok, frame = cap.read()
                    if not ok:
                        self.sample = None
                        self.status = 'Camera interrupted'
                        if self.stop.wait(.1): break
                        continue
                    result = hands.process(cv2.cvtColor(cv2.flip(frame, 1), cv2.COLOR_BGR2RGB))
                    self.status = 'Camera ready'
                    if not result.multi_hand_landmarks:
                        self.sample = None
                        continue
                    h = result.multi_hand_landmarks[0].landmark
                    def dist(a,b): return math.hypot(h[a].x-h[b].x,h[a].y-h[b].y)
                    unit = max(dist(0,9), .025)
                    openness = sum(dist(0,t)>dist(0,p)*1.25 for t,p in [(8,6),(12,10),(16,14),(20,18)])/4
                    pinch = dist(4,8)/unit < .35
                    scale = 1.
                    if len(result.multi_hand_landmarks)>1:
                        other=result.multi_hand_landmarks[1].landmark[9]
                        scale=max(.7,min(1.5,math.hypot(h[9].x-other.x,h[9].y-other.y)*2.5))
                    self.sample=(h[9].x,h[9].y,openness,pinch,scale)
        except Exception as e:
            self.status = 'Camera error: '+str(e)[:100]
            self.sample = None
        finally:
            if cap is not None: cap.release()

    def close(self):
        self.stop.set()
        self.thread.join(timeout=2)
