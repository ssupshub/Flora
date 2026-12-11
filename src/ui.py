import pygame as pg

class UI:
    def __init__(self):
        self.fonts={n:pg.font.SysFont('segoeui',n) for n in (13,16,20,32)}
    def text(self,s,text,pos,size=16,color=(220,224,239)):
        s.blit(self.fonts[size].render(text,True,color),pos)
    def draw(self,s,theme,status,gesture,fps,mouse):
        w,h=s.get_size()
        self.text(s,'F L O R A',(32,25),32)
        self.text(s,'INTERACTIVE BOTANICAL EXPERIENCE',(34,67),13,(145,151,175))
        self.text(s,theme[0],(w-150,35),20,theme[2])
        pg.draw.line(s,(50,52,70),(32,98),(w-32,98))
        self.text(s,gesture,(32,h-100),20,theme[2])
        self.text(s,('Mouse mode' if mouse else status)+'  /  '+str(round(fps))+' FPS',(32,h-70),13)
        self.text(s,'T  Theme     M  Input     H  Hide UI     F  Fullscreen     Esc  Exit',(32,h-38),13,(160,166,185))
        self.text(s,'Move cursor / hand   ·   Hold click / pinch',(max(32,w-350),h-70),13)
