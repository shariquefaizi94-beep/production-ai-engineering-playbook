"""Offline, tenant-scoped lexical + character n-gram retrieval."""
from collections import Counter
from dataclasses import dataclass
from math import log, sqrt
import re

def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def grams(text):
    clean = " ".join(tokens(text))
    return Counter(clean[i:i+3] for i in range(max(0, len(clean)-2)))

def cosine(a, b):
    norm = sqrt(sum(v*v for v in a.values()) * sum(v*v for v in b.values()))
    return sum(v*b.get(k, 0) for k,v in a.items()) / norm if norm else 0.0

@dataclass(frozen=True)
class Document:
    id: str
    tenant: str
    roles: frozenset[str]
    text: str

@dataclass(frozen=True)
class Principal:
    tenant: str
    roles: frozenset[str]

@dataclass(frozen=True)
class Hit:
    id: str
    text: str
    score: float

class Index:
    def __init__(self, documents):
        self.docs = tuple(documents)
        ids = [(d.tenant, d.id) for d in self.docs]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate document ID in tenant")

    def search(self, query, principal, k=3):
        if not 1 <= k <= 20:
            raise ValueError("k must be 1..20")
        q = set(tokens(query))
        if not q:
            return []
        scoped = [d for d in self.docs if d.tenant == principal.tenant and d.roles & principal.roles]
        if not scoped:
            return []
        counts = [Counter(tokens(d.text)) for d in scoped]
        avg = sum(sum(c.values()) for c in counts) / len(counts) or 1
        scored = []
        for d, c in zip(scoped, counts):
            score = 0.0
            length = sum(c.values())
            for term in q:
                df = sum(term in other for other in counts)
                tf = c[term]
                if tf:
                    idf = log(1 + (len(scoped)-df+0.5)/(df+0.5))
                    score += idf * tf * 2.2 / (tf + 1.2*(0.25+0.75*length/avg))
            char_score = cosine(grams(query), grams(d.text))
            scored.append((d, score, char_score))
        # Require lexical overlap for this conservative demo; rank two signals using RRF.
        eligible = [x for x in scored if x[1] > 0]
        lexical = sorted(eligible, key=lambda x: (-x[1], x[0].id))
        char = sorted(eligible, key=lambda x: (-x[2], x[0].id))
        ranks = {}
        for ranking in (lexical, char):
            for i, (d, _, _) in enumerate(ranking, 1):
                ranks[d.id] = ranks.get(d.id, 0) + 1/(60+i)
        ordered = sorted(eligible, key=lambda x: (-ranks[x[0].id], x[0].id))
        return [Hit(d.id, d.text, ranks[d.id]) for d,_,_ in ordered[:k]]

@dataclass(frozen=True)
class Citation:
    document_id: str
    quote: str

def validate_citations(citations, hits):
    allowed = {h.id: h.text for h in hits}
    return bool(citations) and all(c.quote.strip() and c.document_id in allowed and c.quote in allowed[c.document_id] for c in citations)

def answer(query, index, principal):
    """Return retrieved excerpts, not LLM-generated claims."""
    hits = index.search(query, principal)
    if not hits:
        return {"status": "abstain", "citations": []}
    citations = [Citation(hits[0].id, hits[0].text)]
    if not validate_citations(citations, hits):
        return {"status": "abstain", "citations": []}
    return {"status": "evidence", "citations": citations}
