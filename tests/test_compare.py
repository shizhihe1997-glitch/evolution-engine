import unittest
from decimal import Decimal
from scripts.compare import decide


class ComparisonTests(unittest.TestCase):
    def compare(self, **changes):
        data = dict(before_ids=["a", "b"], after_ids=["a", "b"],
                    before=[3, 4], after=[4, 4], direction="max",
                    min_gain=Decimal("0.5"), constraints_ok=True, evidence="test")
        return decide({**data, **changes})[0]

    def test_exact_threshold(self):
        self.assertEqual(self.compare(), "adopt")

    def test_lower_is_better(self):
        self.assertEqual(self.compare(direction="min", after=[2, 3]), "adopt")

    def test_constraint_veto(self):
        self.assertEqual(self.compare(constraints_ok=False), "keep")

    def test_no_change(self):
        self.assertEqual(self.compare(after=[3, 4], min_gain=0), "keep")

    def test_small_gain(self):
        self.assertEqual(self.compare(min_gain=1), "keep")

    def test_hidden_regression(self):
        self.assertEqual(self.compare(after=[2, 9]), "review")

    def test_bad_inputs(self):
        for change in (dict(after_ids=["b", "a"]), dict(evidence="self"),
                       dict(before_ids=["a"]*2, after_ids=["a"]*2),
                       dict(after=[True, 7]), dict(min_gain=-1), dict(after=[])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.compare(**change)
