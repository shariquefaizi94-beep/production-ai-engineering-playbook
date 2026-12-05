# 01 · Architecture and trust boundaries

Separate the control plane from the model. Authenticate the caller and derive authorized tenant/resource scope from trusted identity, not prompt text. Retrieve only permitted records. Preserve source identifiers, versions and provenance. Treat retrieved text as untrusted data.

Require a typed model proposal: operation, arguments, evidence and uncertainty. Validate syntax, then separately authorize the operation and resource. Bind approval to the exact operation, arguments, principal and expiry; recheck authorization during execution. Never allow the model to grant itself permissions.

| Boundary | Failure | Control |
|---|---|---|
| Retrieval | Cross-tenant disclosure | Resource authorization before retrieval |
| Model | Fabricated source | Evidence validation and abstention |
| Tool | Excess privilege | Scoped credentials and argument validation |
| Approval | Changed arguments | Immutable proposal digest and expiry |
| Logging | Secret exposure | Redaction and controlled retention |

## Exercise

Use the offline lab to compare read, write and unknown tool proposals. Extend it with fake tenant IDs and a deterministic ownership check. Add a negative cross-tenant test before implementing any real integration.
