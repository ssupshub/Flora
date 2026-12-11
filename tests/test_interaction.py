import unittest
from src.interaction import Interaction,smooth
class TestInteraction(unittest.TestCase):
    def test_frame_independence(self):
        a=smooth(0,1,1); b=0
        for _ in range(60): b=smooth(b,1,1/60)
        self.assertAlmostEqual(a,b)
    def test_input(self):
        s=Interaction(); s.update((.9,.1,1,True,1.4),.1,0)
        self.assertGreater(s.x,.5); self.assertGreater(s.energy,0); self.assertLess(s.energy,1)
    def test_idle(self):
        s=Interaction(); s.energy=1; s.update(None,.1,0); self.assertLess(s.energy,1)
