# FLORA
A standalone procedural botanical experience for Windows, Python 3.12 x64.

## Run
From PowerShell in this folder:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe main.py
```

No activation or external assets are needed. Allow camera access for gestures. Camera frames are processed locally and not saved. Press M for mouse mode, T for theme, H for immersive mode, F for fullscreen, Escape to exit. Open palm blooms; fist closes; pinch attracts particles; release emits particles; two hands change scale. Mouse click gathers particles. Camera failure enables mouse fallback.

Architecture: app owns the main loop, tracking owns the camera worker, flower and particles own procedural rendering, physics owns frame-rate independent smoothing, UI owns HUD, config owns theme settings. The dependency pins preserve the legacy MediaPipe Hands API and NumPy 1.x compatibility. Runtime performance depends on hardware. No camera or Windows runtime testing has been performed.
