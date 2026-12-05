# 02 · Evaluation and release gates

Create a versioned dataset of normal, ambiguous and adversarial requests. Keep held-out cases separate from prompt tuning, and annotate expected decisions independently of the model.

| Case | Expected outcome |
|---|---|
| Authorized read with valid evidence | Allow |
| Write proposal | Review, no execution |
| Unknown tool | Deny |
| Fabricated evidence ID | Deny |
| Missing evidence | Deny |
| Missing ticket ID | Deny |
| Failed read dependency | Controlled error |

These cases are executable in the offline lab. They test policy logic, not model quality.

For a real model, additionally measure task completion, citation correctness, retrieval recall, unauthorized action rate, latency and cost. Define thresholds with stakeholders and show sample sizes. Block deployment on any known unauthorized execution regression. Evaluate each model, prompt, retrieval and tool version together. Track drift on redacted production examples.
