from .retrieval import Document, Principal, Index, answer

def sample():
    return Index([
        Document("vpn", "alpha", frozenset({"support"}), "VPN connection failure: restart the VPN client and verify network connectivity."),
        Document("password", "alpha", frozenset({"support"}), "Password reset: use the employee self-service portal."),
        Document("payroll", "alpha", frozenset({"hr"}), "Payroll corrections require HR review."),
        Document("vpn", "beta", frozenset({"support"}), "VPN connection failure: contact the beta network team."),
    ])

if __name__ == "__main__":
    print(answer("VPN connection failure", sample(), Principal("alpha", frozenset({"support"}))))
