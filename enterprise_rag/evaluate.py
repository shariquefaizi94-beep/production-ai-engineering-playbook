"""Small synthetic benchmark for retrieval, not model answer quality."""
from .demo import sample
from .retrieval import Principal

def evaluate(index, cases, k=3):
    if not cases:
        raise ValueError("evaluation requires cases")
    hit_sum = rr_sum = 0.0
    for query, principal, expected in cases:
        ids = [hit.id for hit in index.search(query, principal, k)]
        hit_sum += expected in ids
        rr_sum += 1/(ids.index(expected)+1) if expected in ids else 0
    return {"cases": len(cases), "hit_at_k": hit_sum/len(cases), "mrr_at_k": rr_sum/len(cases)}

if __name__ == "__main__":
    p = Principal("alpha", frozenset({"support"}))
    print(evaluate(sample(), [("VPN connection", p, "vpn"), ("password reset", p, "password")]))
