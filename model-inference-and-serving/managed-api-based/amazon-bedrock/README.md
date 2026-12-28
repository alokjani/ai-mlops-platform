# Amazon Bedrock - Managed Inference Reference

## Objective

Define a reference architecture where applications consume provider-managed foundation models through Amazon Bedrock APIs rather than operating GPU infrastructure and model-serving runtimes.

## Reference architecture

~~~text
Application / Agent
        |
        v
Internal AI Service / Model Client
        |
        +---- Identity and authorization
        +---- Policy and guardrails
        +---- Routing, quotas and request controls
        |
        v
Amazon Bedrock Runtime API
        |
        v
Provider-managed foundation model

Telemetry:
- Request latency and outcome
- Provider throttling and errors
- Input/output token usage
- Model identifier and quality evaluation
- Cost attribution
~~~

## Ownership boundary

The cloud provider operates:
- Model hosting infrastructure
- GPU/accelerator capacity
- Model-serving runtime
- Provider-side scaling and infrastructure maintenance

The consuming platform team owns:
- AWS identity and least-privilege permissions
- Model access enablement and regional selection
- Private network connectivity where supported and required
- API client, request contracts and timeout policies
- Quotas, throttling and application-level concurrency
- Guardrails, data handling and audit controls
- Usage, latency, error and cost observability
- Retry, circuit breaker and fallback strategies

## Architecture variants to add

- Direct application-to-Bedrock integration
- Centralized internal model access service
- Multi-model routing across Bedrock foundation models
- Multi-provider routing across managed API providers
- Private network access and enterprise security controls
- Resilient API consumption with fallback and degraded modes

## Design considerations

- Model availability by region and account
- Model access prerequisites and service quotas
- Input/output token pricing and cost attribution
- Request and response limits
- Provider throttling and transient failures
- Timeout, retry and idempotency behaviour
- Data processing, retention and residency requirements
- Guardrails, content filters and policy enforcement
- Model version changes and evaluation before promotion
- Portability and provider-specific API features

## Important distinction

Managed API consumption removes the need to operate GPU nodes and serving runtimes. It does not remove the need for platform engineering. Identity, policy, traffic controls, reliability, observability, evaluation and FinOps remain platform responsibilities.
