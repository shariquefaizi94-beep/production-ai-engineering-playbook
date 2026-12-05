import unittest
from engine import Engine, Proposal

class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.engine = Engine({"r1"}, lambda ticket: self.calls.append(ticket) or "open")
    def test_read(self):
        self.assertEqual(self.engine.evaluate(Proposal("read_ticket", "1", ("r1",)))["result"], "open")
        self.assertEqual(self.calls, ["1"])
    def test_write_review(self):
        self.assertEqual(self.engine.evaluate(Proposal("update_ticket", "1", ("r1",)))["decision"], "review")
        self.assertEqual(self.calls, [])
    def test_unknown_tool(self):
        self.assertEqual(self.engine.evaluate(Proposal("delete_ticket", "1", ("r1",)))["decision"], "deny")
        self.assertEqual(self.calls, [])
    def test_forged_evidence(self):
        self.assertEqual(self.engine.evaluate(Proposal("read_ticket", "1", ("fake",)))["decision"], "deny")
        self.assertEqual(self.calls, [])
    def test_empty_evidence(self):
        self.assertEqual(self.engine.evaluate(Proposal("read_ticket", "1", ()))["decision"], "deny")
    def test_empty_ticket(self):
        self.assertEqual(self.engine.evaluate(Proposal("read_ticket", "", ("r1",)))["decision"], "deny")
    def test_failure(self):
        def fail(_):
            raise RuntimeError("secret")
        result = Engine({"r1"}, fail).evaluate(Proposal("read_ticket", "1", ("r1",)))
        self.assertEqual(result["error"], "tool failed")
        self.assertNotIn("secret", str(result))

if __name__ == "__main__":
    unittest.main()
