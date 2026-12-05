"""Deterministic agent orchestration lab. No external services."""
from dataclasses import dataclass, field
from enum import Enum
from hashlib import sha256
import json
from time import monotonic
from typing import Callable

class State(str, Enum):
    READY = "ready"
    REVIEW = "review"
    DONE = "done"
    DENIED = "denied"
    FAILED = "failed"

@dataclass(frozen=True)
class Action:
    tool: str
    ticket: str
    value: str = ""

@dataclass(frozen=True)
class Approval:
    digest: str
    reviewer: str
    expires: float

@dataclass
class Workflow:
    principal: str
    allowed_tickets: frozenset[str]
    reviewers: frozenset[str]
    read: Callable[[str], str]
    write: Callable[[str, str, str], str]
    budget: int = 3
    state: State = State.READY
    trace: list[str] = field(default_factory=list)
    pending: Action | None = None
    result: str | None = None

    def digest(self, action: Action) -> str:
        return sha256(json.dumps([self.principal, action.tool, action.ticket, action.value]).encode()).hexdigest()

    def _finish(self, state: State, reason: str) -> State:
        self.state = state
        self.trace.append(reason)
        return state

    def propose(self, action: Action) -> State:
        if self.state != State.READY:
            raise RuntimeError("workflow is not ready")
        if self.budget <= 0:
            return self._finish(State.DENIED, "budget_exhausted")
        self.budget -= 1
        if action.ticket not in self.allowed_tickets:
            return self._finish(State.DENIED, "resource_denied")
        if action.tool == "read":
            return self._execute(action)
        if action.tool == "update" and action.value in {"open", "resolved"}:
            self.pending = action
            return self._finish(State.REVIEW, "approval_required")
        return self._finish(State.DENIED, "invalid_tool_or_arguments")

    def approve(self, approval: Approval, now: float | None = None) -> State:
        if self.state != State.REVIEW or self.pending is None:
            raise RuntimeError("no pending proposal")
        action = self.pending
        now = monotonic() if now is None else now
        self.pending = None
        if (approval.reviewer not in self.reviewers or approval.reviewer == self.principal
            or approval.expires <= now or approval.digest != self.digest(action)
            or action.ticket not in self.allowed_tickets):
            return self._finish(State.DENIED, "approval_denied")
        return self._execute(action)

    def reject(self) -> State:
        if self.state != State.REVIEW:
            raise RuntimeError("no pending proposal")
        self.pending = None
        return self._finish(State.DENIED, "review_rejected")

    def _execute(self, action: Action) -> State:
        try:
            self.result = (self.read(action.ticket) if action.tool == "read"
                           else self.write(action.ticket, action.value, self.digest(action)))
            return self._finish(State.DONE, "tool_succeeded")
        except Exception:
            return self._finish(State.FAILED, "tool_failed_reconcile_before_retry")
