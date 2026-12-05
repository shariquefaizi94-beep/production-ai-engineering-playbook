# Enterprise RAG Engineering

A dependency-free lab for retrieval, authorization-first search, rank fusion, source provenance and measurable retrieval quality.

## Quick start
From the playbook directory, run:

```bash
python -m enterprise_rag.demo
python -m enterprise_rag.evaluate
python -m unittest -v test_enterprise_rag
```

## Architecture
```mermaid
flowchart TD
 Q[Question] --> P[Trusted principal]
 P --> F[Tenant and role filter]
 F --> L[BM25 lexical ranking]
 F --> C[Character n-gram ranking]
 L --> R[Reciprocal rank fusion]
 C --> R
 R --> E[Evidence excerpts]
 E --> V{Citation validation}
 V -->|Valid| A[Evidence response]
 V -->|None or invalid| X[Abstain]
```

## Implementation
- Filter tenant and role scope before ranking; even corpus statistics use only scoped documents.
- Score lexical terms with BM25 and character trigrams with cosine similarity, then fuse ranks using RRF.
- Require lexical overlap as a conservative baseline. This can miss synonyms and paraphrases.
- Return verbatim source excerpts and reject fabricated IDs or quotes; abstain if nothing matches.
- Evaluate hit@k and reciprocal rank against small, labeled synthetic cases.

## Production design checklist
| Area | Recommended implementation |
|---|---|
| Ingestion | Versioned source IDs, incremental indexing, deduplication and deletion propagation |
| Chunking | Preserve section boundaries and source offsets; evaluate chunk sizes |
| Embeddings | Version embedding model and dimensions; test semantic retrieval on held-out examples |
| Vector search | Filter authorization before nearest-neighbor retrieval; verify actual database semantics |
| Reranking | Compare cross-encoder or model-based reranking against latency and retrieval quality |
| Knowledge graphs | Add permission-scoped entity and relationship traversal for multi-hop questions |
| Generation | Require grounded answers with citations, evaluate entailment independently, and abstain on uncertainty |
| Security | Derive principal from authenticated server-side identity; never trust prompt-supplied roles |
| Operations | Monitor latency, recall, drift, stale documents and cost per useful answer |

## Limitations
This is an educational extractive retrieval lab, not a production RAG platform. Character n-grams are not dense semantic embeddings; no external vector database, model, graph database, reranker or LLM is integrated. Principal objects simulate trusted authentication; real identity and ACL enforcement are not implemented. A matching quotation establishes textual provenance, not factual accuracy or entailment. Retrieved text may include malicious instructions; the demo returns it as evidence without executing it. Real generation must isolate untrusted context and enforce tool permissions independently. Synthetic metrics are illustrative, not evidence of production quality.

[Back to playbook](../README.md)
