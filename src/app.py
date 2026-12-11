import math
import pygame as pg
from .config import SIZE,FPS,THEMES
from .tracking import Tracker
from .flower import Flower
from .particles import Particles
from .ui import UI

def background(size,color):
    w,h=size
    small=pg.Surface((160,100))
    for y in range(100):
        for x in range(160):
            d=math.exp(-((x-80)**2/1800+(y-48)**2/850))
            small.set_at((x,y),tuple(int(8+c*d*.13) for c in color))
    return pg.transform.smoothscale(small,size)

def run():
    pg.init()
    screen=pg.display.set_mode(SIZE,pg.RESIZABLE)
    pg.display.set_caption('FLORA | Interactive Botanical Experience')
    clock=pg.time.Clock(); tracker=Tracker(); flower=Flower(); particles=Particles(); ui=UI()
    theme_id=0; hud=True; mouse=False; fullscreen=False; running=True; t=0; last_pinch=False
    bg=None; bg_key=None
    try:
        while running:
            dt=min(clock.tick(FPS)/1000,.05); t+=dt
            for e in pg.event.get():
                if e.type==pg.QUIT: running=False
                elif e.type==pg.KEYDOWN:
                    if e.key==pg.K_ESCAPE: running=False
                    elif e.key==pg.K_t: theme_id=(theme_id+1)%len(THEMES)
                    elif e.key==pg.K_h: hud=not hud
                    elif e.key==pg.K_m: mouse=not mouse
                    elif e.key==pg.K_f:
                        fullscreen=not fullscreen
                        screen=pg.display.set_mode((0,0) if fullscreen else SIZE,pg.FULLSCREEN if fullscreen else pg.RESIZABLE)
            w,h=screen.get_size(); theme=THEMES[theme_id]
            sample=tracker.sample; fallback=mouse or tracker.status.startswith(('Camera unavailable','Camera error','Camera interrupted'))
            if fallback:
                x,y=pg.mouse.get_pos(); pinch=pg.mouse.get_pressed()[0]
                target=(.2+.6*x/max(w,1),.23+.53*y/max(h,1),.35 if pinch else 1.,1.)
                gesture='Gathering light' if pinch else 'Mouse exploration'
            elif sample is not None:
                x,y,bloom,pinch,scale=sample
                target=(.2+.6*x,.23+.53*y,bloom,scale)
                gesture='Gathering light' if pinch else ('Bloom' if bloom>.6 else 'Resting petals')
            else:
                pinch=False; target=(.5,.49,.76+.13*math.sin(t*1.3),1.)
                gesture='Ambient mode / show your hand'
            flower.update(target,dt)
            key=(screen.get_size(),theme_id)
            if key!=bg_key: bg=background(key[0],theme[1]); bg_key=key
            screen.blit(bg,(0,0))
            center=(int(flower.x*w),int(flower.y*h))
            particles.update(dt,center,(w,h),pinch,last_pinch and not pinch)
            particles.draw(screen,theme[2]); flower.draw(screen,t,theme)
            if hud: ui.draw(screen,theme,tracker.status,gesture,clock.get_fps(),fallback)
            pg.display.flip(); last_pinch=pinch
    finally:
        tracker.close(); pg.quit()
