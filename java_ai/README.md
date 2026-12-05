# Java AI Engineering

A Java 21 policy gateway lab for service-oriented AI architecture. Run `java PolicyGateway.java` using a JDK 21. Six checks demonstrate resource scope, tenant scope, tool allowlisting, review and failure handling.

## Spring AI integration blueprint
Keep a Spring AI ChatClient adapter separate from domain services and authorization. Parse model proposals into typed records, validate parameters, derive tenant identity from Spring Security, and route only authorized reads through the gateway. Place write proposals into a durable approval queue. Use Kafka outbox events for approved work, and idempotent consumers to handle redelivery.

```mermaid
flowchart TD
 A[REST controller] --> B[Model adapter]
 B --> C[Typed proposal]
 C --> D{Policy gateway}
 D -->|Read| E[Domain service]
 D -->|Write| F[Approval queue]
 F --> G[Outbox and Kafka]
```

Use transaction boundaries around domain updates and outbox records; never hold a database transaction open during inference. Add a timeout, concurrency bulkhead and structured telemetry around model calls.

[Spring AI reference](https://docs.spring.io/spring-ai/reference/) · [Back](../README.md)

The lab is plain Java, not a running Spring Boot or Kafka integration. Identity is synthetic; writes are not executed.
