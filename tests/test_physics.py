import unittest
try:import pybullet
except ImportError:pybullet=None
from regrasp.physics import mission
@unittest.skipIf(pybullet is None,"optional physics dependency")
class TestPhysics(unittest.TestCase):
    def test_mission_bounds(self):
        for policy in ("fixed","retry"):
            r=mission(0,policy)
            self.assertTrue(1<=len(r["attempts"])<=2)
            self.assertEqual(r["success"],r["attempts"][-1]["success"])
