import math

def smooth(current, target, dt, speed=7):
    return current+(target-current)*(1-math.exp(-speed*dt))
