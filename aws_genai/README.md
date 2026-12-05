# AWS Generative AI Engineering

A Bedrock Converse request-policy lab. Offline tests use a fake runtime client; no AWS resources are deployed.

```mermaid
flowchart TD
 A[API Gateway] --> B[Authenticated service]
 B --> C[Model allowlist and budget]
 C --> D[Bedrock runtime]
 D --> E[Response validation]
 E --> F[Redacted telemetry]
```

## Deployment design
Use a least-privilege runtime role; scope model access and enforce the intended guardrail through IAM conditions. Use private networking where supported, encrypt persisted data, restrict log access and set budget alarms. Keep region, model ID and guardrail version explicit. Review data residency and provider terms before deployment. Guardrails complement rather than replace authorization.

The adapter accepts an already configured runtime client; an integrator can supply boto3's bedrock-runtime client explicitly. No credential lookup or network call happens during tests. Check model availability and pricing in the target region before any live invocation.

[Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html) · [Guardrail IAM enforcement](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-permissions-id.html) · [Back](../README.md)
