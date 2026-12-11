import argparse, time
import pygame as pg
from .interaction import Interaction
from .interface import Interface, THEMES
from .tracking import Tracker

def run():
    parser=argparse.ArgumentParser(); parser.add_argument('--mouse',action='store_true'); parser.add_argument('--safe',action='store_true'); args=parser.parse_args()
    pg.init(); size=(1280,800); renderer=None; tracker=None
    try:
        if not args.safe:
            try:
                pg.display.gl_set_attribute(pg.GL_CONTEXT_MAJOR_VERSION,3); pg.display.gl_set_attribute(pg.GL_CONTEXT_MINOR_VERSION,3)
                pg.display.gl_set_attribute(pg.GL_CONTEXT_PROFILE_MASK,pg.GL_CONTEXT_PROFILE_CORE)
                pg.display.set_mode(size,pg.OPENGL|pg.DOUBLEBUF|pg.RESIZABLE)
                from .graphics import Renderer
                renderer=Renderer()
            except Exception as exc: print('GPU unavailable, using safe renderer:',exc)
        if renderer is None:
            screen=pg.display.set_mode(size,pg.RESIZABLE)
            from .flower import Flower
            from .particles import Particles
            from .config import THEMES as oldthemes
            flower=Flower(); particles=Particles()
        pg.display.set_caption('FLORA 2.0 | REBIRTH'); clock=pg.time.Clock(); ui=Interface(); state=Interaction()
        mouse=args.mouse; tracker=None if mouse else Tracker(); mode=previous=theme=0; transition=1.; hud=True; quality=60; running=True; t=0.; last_pinch=False
        while running:
            dt=min(clock.tick(quality)/1000,.05); t+=dt; transition=min(1.,transition+dt*1.8)
            for e in pg.event.get():
                action=None
                if e.type==pg.QUIT: running=False
                elif e.type==pg.KEYDOWN:
                    if e.key==pg.K_ESCAPE: running=False
                    elif e.key==pg.K_h: action=('hud',0)
                    elif e.key==pg.K_m: action=('mouse',0)
                    elif e.key==pg.K_t: action=('theme',(theme+1)%len(THEMES))
                    elif pg.K_1<=e.key<=pg.K_5: action=('mode',e.key-pg.K_1)
                    elif e.key==pg.K_q: action=('quality',0)
                elif e.type==pg.MOUSEBUTTONDOWN and e.button==1 and hud: action=ui.click(e.pos)
                if action:
                    kind,v=action
                    if kind=='mode' and v!=mode: previous,mode,transition=mode,v,0.
                    elif kind=='theme': theme=v
                    elif kind=='hud': hud=not hud
                    elif kind=='quality': quality=30 if quality==60 else 60
                    elif kind=='mouse':
                        mouse=not mouse
                        if not mouse and tracker is None: tracker=Tracker()
            w,h=pg.display.get_window_size(); size=(max(w,1),max(h,1)); status=tracker.status if tracker else 'Camera off'
            fallback=mouse or status.startswith(('Camera unavailable','Camera error','Camera interrupted'))
            if fallback:
                x,y=pg.mouse.get_pos(); p=pg.mouse.get_pressed()[0] and not (hud and ui.click((x,y)))
                sample=(.2+.6*x/size[0],.2+.6*y/size[1],.4 if p else 1.,bool(p),1.)
            else: sample=tracker.sample if tracker else None
            state.update(sample,dt,t); gesture='Ambient / show your hand' if sample is None else ('Gathering light' if sample[3] else 'Blooming' if sample[2]>.6 else 'Resting petals')
            overlay=ui.draw(size,mode,theme,status,gesture,clock.get_fps(),fallback,('GPU' if renderer else 'SAFE')+f' {quality}Hz') if hud else None
            if renderer:
                renderer.draw(size,dict(center=(state.x,1-state.y),time=t,bloom=state.bloom,energy=state.energy,scale=state.scale,mode=float(mode),previous=float(previous),transition=transition,rotation=state.rotation,tint=THEMES[theme][1]),overlay)
            else:
                screen=pg.display.get_surface(); screen.fill((8,12,22)); old=oldthemes[theme%len(oldthemes)]; flower.update((state.x,state.y,state.bloom,state.scale),dt); pinch=state.energy>.5
                particles.update(dt,(int(state.x*w),int(state.y*h)),size,pinch,last_pinch and not pinch); particles.draw(screen,old[2]); flower.draw(screen,t,old); last_pinch=pinch
                if overlay: screen.blit(overlay,(0,0))
            pg.display.flip()
    finally:
        if tracker: tracker.close()
        pg.quit()
