from time import monotonic
from .workflow import Action, Approval, Workflow

def main():
    tickets = {"INC-42": "open"}
    seen = set()
    def write(ticket, value, key):
        if key not in seen:
            tickets[ticket] = value
            seen.add(key)
        return tickets[ticket]
    flow = Workflow("operator", frozenset(tickets), frozenset({"supervisor"}), tickets.__getitem__, write)
    proposal = Action("update", "INC-42", "resolved")
    print("Before approval:", flow.propose(proposal).value, tickets)
    approval = Approval(flow.digest(proposal), "supervisor", monotonic() + 60)
    print("After approval:", flow.approve(approval).value, tickets)
    print("Trace:", flow.trace)

if __name__ == "__main__":
    main()
