import math
import pygame as pg
from .physics import smooth

class Flower:
    def __init__(self):
        self.x,self.y=.5,.49
        self.bloom=.85
        self.scale=1.
        self.cache={}

    def update(self, target, dt):
        x,y,bloom,scale=target
        self.x=smooth(self.x,x,dt,4)
        self.y=smooth(self.y,y,dt,4)
        self.bloom=smooth(self.bloom,bloom,dt,5)
        self.scale=smooth(self.scale,scale,dt,4)

    def petal(self,color, length,width):
        key=(color,length,width)
        if key in self.cache: return self.cache[key]
        if len(self.cache)>100: self.cache.clear()
        s=pg.Surface((width*2,length*2),pg.SRCALPHA)
        cx,cy=width,length
        for j in range(20,0,-1):
            f=j/20
            points=[]
            for i in range(33):
                t=i/32
                points.append((cx+math.sin(math.pi*t)**.8*width*.85*f,cy-t*length*.95))
            for i in range(32,-1,-1):
                t=i/32
                points.append((cx-math.sin(math.pi*t)**.8*width*.85*f,cy-t*length*.95))
            c=tuple(min(255,int(v*(1.12-.55*f)+25*(1-f))) for v in color)
            pg.draw.polygon(s,(*c,190),points)
        pg.draw.aaline(s,(*color,220),(cx,cy),(cx,cy-length*.86))
        self.cache[key]=s
        return s

    def draw(self,surface,t,theme):
        w,h=surface.get_size(); center=(int(self.x*w),int(self.y*h))
        radius=min(w,h)*.27*self.scale*(.97+.03*math.sin(t*1.5))
        for layer,count in [(0,13),(1,10),(2,7)]:
            length=max(24,int(radius*(1-layer*.22)*(.28+.72*self.bloom)/8)*8)
            width=max(12,int(radius*(.23-layer*.035)/8)*8)
            color=theme[1] if layer==0 else theme[2]
            petal=self.petal(color,length,width)
            for i in range(count):
                angle=i*360/count+layer*19+t*(3+layer)+math.sin(t*1.7+i)*5
                rotated=pg.transform.rotozoom(petal,angle,1)
                surface.blit(rotated,rotated.get_rect(center=center))
        for r in range(26,0,-2):
            pg.draw.circle(surface,tuple(min(255,int(v*(1-r/65)+50)) for v in theme[2]),center,r)
        for i in range(45):
            a=i*2.39996+t*.2; r=3.4*math.sqrt(i)
            pg.draw.circle(surface,(255,235,190),(int(center[0]+r*math.cos(a)),int(center[1]+r*math.sin(a))),2)
        return center
