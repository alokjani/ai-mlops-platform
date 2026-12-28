# Shared Inference Platform Capabilities

These capabilities apply across self-hosted and managed API-based inference. The platform contracts and engineering outcomes are reusable, but implementation details must reflect the ownership boundary of each architecture family.

## Capability areas

| Capability | Self-hosted implementation examples | Managed API-based implementation examples |
|---|---|---|
| Identity and access | Kubernetes workload identity, service accounts, model registry access | IAM roles, workload identity, provider API authorization |
| Security and governance | Image and model supply chain, network policies, secrets, data controls | Provider access policies, guardrails, data handling, audit controls |
| API and traffic management | Inference gateway, routing, concurrency and request scheduling | Model client/service, provider routing, quotas and throttling |
| Observability and evaluation | GPU telemetry, runtime metrics, KV cache, request metrics and model quality | Latency, provider errors, throttling, token usage, cost and model quality |
| Reliability | Pod health, node failure, capacity, rollout and runtime recovery | Timeouts, retries, circuit breakers, provider availability and fallback |
| FinOps | GPU utilization, capacity planning and cost per token | Token consumption, model selection and provider cost attribution |

## Design principle

Reuse common standards, interfaces, policy models and operational practices where they make sense. Do not force identical implementations across the two architecture families.

For example, self-hosted observability must include GPU and serving-runtime signals. Managed API observability focuses on request outcomes, provider throttling, token consumption and model quality.

Each capability area will receive its own implementation guidance as the reference architectures mature.
