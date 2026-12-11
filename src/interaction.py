import math

def smooth(a,b,dt,speed=8): return a+(b-a)*(1-math.exp(-speed*dt))
class Interaction:
    def __init__(self):
        self.x=.5; self.y=.5; self.bloom=.8; self.energy=0.; self.scale=1.; self.rotation=0.
    def update(self,sample,dt,t):
        x,y,b,p,s=sample if sample is not None else (.5,.5,.8+.12*math.sin(t),False,1.)
        self.rotation+=max(-1.,min(1.,(x-self.x)*3))*dt
        for name,value in [('x',x),('y',y),('bloom',b),('energy',float(p)),('scale',s)]:
            setattr(self,name,smooth(getattr(self,name),value,dt))
