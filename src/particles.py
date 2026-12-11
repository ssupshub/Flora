import random, math
import pygame as pg

class Particles:
    def __init__(self):
        self.items=[]
        self.acc=0
    def update(self,dt,center,size,pinch,burst=False):
        self.acc+=dt*28
        n=int(self.acc); self.acc-=n
        if burst: n+=65
        for _ in range(min(n, max(0,240-len(self.items)))):
            a=random.random()*math.tau; r=random.uniform(35,140)
            self.items.append([center[0]+math.cos(a)*r,center[1]+math.sin(a)*r,math.cos(a)*random.uniform(12,55),math.sin(a)*random.uniform(12,55),random.uniform(1.5,4),random.randint(1,3)])
        for p in self.items:
            if pinch:
                dx,dy=center[0]-p[0],center[1]-p[1]; d=max(15,math.hypot(dx,dy))
                p[2]+=dx/d*180*dt; p[3]+=dy/d*180*dt
            p[0]+=p[2]*dt; p[1]+=p[3]*dt; p[4]-=dt
        self.items=[p for p in self.items if p[4]>0]
    def draw(self,surface,color):
        for x,y,vx,vy,life,r in self.items:
            c=tuple(int(v*min(1,life)*.8) for v in color)
            pg.draw.circle(surface,c,(int(x),int(y)),r)
