import unittest
from regrasp import Selector, trial
class TestAlgorithm(unittest.TestCase):
    def test_failure_changes_preference(self):
        s=Selector(["a","b"]);s.update("a",False)
        self.assertEqual(s.choose(),"b")
    def test_no_repeat(self):
        self.assertIsNone(Selector(["a"]).choose(["a"]))
    def test_budget(self):
        for r in trial().values():
            self.assertLessEqual(r["attempts"],2*r["episodes"])
