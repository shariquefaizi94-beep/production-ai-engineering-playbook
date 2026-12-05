"""Offline reference for policy-gated agent execution; no model or credentials required."""
from dataclasses import dataclass
from enum import Enum
from typing import Callable

class Decision(str, Enum):
    ALLOW = "allow"
    REVIEW = "review"
    DENY = "deny"

@dataclass(frozen=True)
class Proposal:
    tool: str
    ticket: str
    evidence: tuple[str, ...]

class Engine:
    def __init__(self, trusted_evidence: set[str], read_ticket: Callable[[str], str]):
        self.trusted_evidence = frozenset(trusted_evidence)
        self.read_ticket = read_ticket

    def evaluate(self, proposal: Proposal) -> dict:
        if not proposal.ticket or not proposal.evidence or not set(proposal.evidence) <= self.trusted_evidence:
            return {"decision": Decision.DENY.value, "reason": "invalid evidence or ticket"}
        if proposal.tool == "read_ticket":
            try:
                return {"decision": Decision.ALLOW.value, "result": self.read_ticket(proposal.ticket)}
            except Exception:
                return {"decision": Decision.ALLOW.value, "error": "tool failed"}
        if proposal.tool == "update_ticket":
            return {"decision": Decision.REVIEW.value, "reason": "write requires authorization"}
        return {"decision": Decision.DENY.value, "reason": "tool not allowlisted"}

if __name__ == "__main__":
    import json
    engine = Engine({"runbook-1"}, lambda ticket: f"Ticket {ticket}: open")
    for tool in ("read_ticket", "update_ticket", "delete_ticket"):
        print(json.dumps(engine.evaluate(Proposal(tool, "DEMO-1", ("runbook-1",)))))
