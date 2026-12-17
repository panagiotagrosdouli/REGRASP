import unittest
from regrasp.nonstationary import trial,benchmark
class TestPhase3(unittest.TestCase):
    def test_budget(self):
        for r in trial(0,20).values(): self.assertLessEqual(r["attempts_per_episode"],2)
    def test_no_discount_equivalence(self):
        r=trial(0,30,1)
        self.assertEqual(r["cumulative"],r["discounted"])
    def test_repeat(self):
        self.assertEqual(benchmark(2,20),benchmark(2,20))
