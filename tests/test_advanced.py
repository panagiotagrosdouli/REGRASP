import unittest
from regrasp.contextual import Contextual,trial,benchmark
class TestAdvanced(unittest.TestCase):
    def test_context_isolation(self):
        s=Contextual()
        s.update("small","pinch",True)
        self.assertEqual(s.stats("large","pinch"),[1,1])
        self.assertEqual(s.stats("small","pinch"),[2,1])
    def test_budget(self):
        for r in trial(0,20,1).values():
            self.assertEqual(r["attempts_per_episode"],1)
    def test_reproducibility(self):
        self.assertEqual(benchmark(2,10),benchmark(2,10))
