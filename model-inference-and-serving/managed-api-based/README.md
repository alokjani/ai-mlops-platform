# Managed API-based Inference

## Purpose

This architecture family covers model inference consumed through provider-managed APIs. The provider operates model hosting, accelerator infrastructure and the serving runtime.

The platform team remains responsible for secure and reliable consumption.

## Platform responsibilities

- Provider and model selection
- Workload identity and least-privilege authorization
- Network connectivity and request controls
- Model access policies, guardrails and data handling
- API contracts, routing and provider abstraction
- Quotas, throttling and application-level concurrency
- Timeouts, retries, circuit breakers and fallback
- Latency, errors, token usage, quality and cost observability
- Model version evaluation and controlled rollout

## Implementations

- [Amazon Bedrock](amazon-bedrock/README.md) - initial managed inference reference.

Additional providers such as Azure OpenAI, Google Vertex AI or specialist inference API providers can be added as separate implementations.

## Ownership boundary

The provider owns the underlying model-serving infrastructure. The consuming platform team owns the identity, policy, connectivity, traffic management, resilience, observability, evaluation and FinOps controls around API usage.

Managed inference reduces infrastructure operations. It does not remove platform engineering responsibilities.
