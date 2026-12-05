import unittest
from agentic_ai.workflow import Action, Approval, State, Workflow

class AgentTests(unittest.TestCase):
    def setUp(self):
        self.writes = []
        self.flow = Workflow("alice", frozenset({"1"}), frozenset({"reviewer", "alice"}),
                             lambda t: "open", lambda *args: self.writes.append(args) or "resolved")
        self.action = Action("update", "1", "resolved")
    def stage(self):
        self.assertEqual(self.flow.propose(self.action), State.REVIEW)
        self.assertEqual(self.writes, [])
    def approval(self, reviewer="reviewer", digest=None, expiry=10):
        return Approval(digest or self.flow.digest(self.action), reviewer, expiry)
    def test_read(self):
        self.assertEqual(self.flow.propose(Action("read", "1")), State.DONE)
        self.assertEqual(self.flow.result, "open")
    def test_approved_write(self):
        self.stage()
        self.assertEqual(self.flow.approve(self.approval(), now=1), State.DONE)
        self.assertEqual(len(self.writes), 1)
        with self.assertRaises(RuntimeError):
            self.flow.approve(self.approval(), now=1)
    def test_unknown_tool(self):
        self.assertEqual(self.flow.propose(Action("delete", "1")), State.DENIED)
    def test_out_of_scope(self):
        self.assertEqual(self.flow.propose(Action("read", "2")), State.DENIED)
    def test_invalid_arguments(self):
        self.assertEqual(self.flow.propose(Action("update", "1", "admin")), State.DENIED)
    def test_expired(self):
        self.stage()
        self.assertEqual(self.flow.approve(self.approval(expiry=1), now=1), State.DENIED)
        self.assertFalse(self.writes)
    def test_wrong_digest(self):
        self.stage()
        self.assertEqual(self.flow.approve(self.approval(digest="wrong"), now=1), State.DENIED)
    def test_self_approval(self):
        self.stage()
        self.assertEqual(self.flow.approve(self.approval(reviewer="alice"), now=1), State.DENIED)
    def test_unknown_reviewer(self):
        self.stage()
        self.assertEqual(self.flow.approve(self.approval(reviewer="unknown"), now=1), State.DENIED)
    def test_rejection(self):
        self.stage()
        self.assertEqual(self.flow.reject(), State.DENIED)
        self.assertFalse(self.writes)
    def test_budget(self):
        self.flow.budget = 0
        self.assertEqual(self.flow.propose(self.action), State.DENIED)
    def test_dependency_failure(self):
        def fail(_):
            raise RuntimeError("private")
        self.flow.read = fail
        self.assertEqual(self.flow.propose(Action("read", "1")), State.FAILED)
        self.assertNotIn("private", str(self.flow.trace))
