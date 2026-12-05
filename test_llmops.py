import unittest
from llmops.metrics import Event, summarize, release
class TestMetrics(unittest.TestCase):
    def test_percentile(self):
        self.assertEqual(summarize([Event(i,1,True) for i in range(1,21)])["p95_ms"],19)
    def test_release(self):
        self.assertTrue(release(summarize([Event(10,2,True)]*20)))
    def test_minimum(self):
        self.assertFalse(release(summarize([Event(10,2,True)])))
    def test_unauthorized(self):
        self.assertFalse(release(summarize([Event(10,2,True)]*19+[Event(10,2,True,True)])))
    def test_latency(self):
        self.assertFalse(release(summarize([Event(1001,2,True)]*20)))
    def test_failure(self):
        self.assertFalse(release(summarize([Event(10,2,False)]*20)))
    def test_invalid(self):
        for e in (Event(-1,1,True),Event(float("nan"),1,True)):
            with self.assertRaises(ValueError): summarize([e])
    def test_empty(self):
        with self.assertRaises(ValueError): summarize([])
