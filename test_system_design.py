import unittest
from system_design.capacity import estimate
class TestCapacity(unittest.TestCase):
    def test_example(self):
        d=estimate(10,2,3,1000,2)
        self.assertEqual(d["peak_concurrency"],60)
        self.assertEqual(d["daily_cost"],1728)
    def test_zero(self):
        self.assertEqual(estimate(0,2,1,100,2)["daily_requests"],0)
    def test_round_up(self):
        self.assertEqual(estimate(1,0.5,1,1,1)["peak_concurrency"],1)
    def test_invalid(self):
        for x in (-1,float("inf")):
            with self.assertRaises(ValueError): estimate(x,1,1,1,1)
    def test_peak(self):
        with self.assertRaises(ValueError): estimate(1,1,.5,1,1)
