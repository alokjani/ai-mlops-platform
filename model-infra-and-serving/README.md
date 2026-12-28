# Model Infrastructure and Serving

## Purpose

This pillar covers the infrastructure and platform capabilities required to consume and operate model inference reliably at scale.

It supports two distinct deployment models. Keep their reference architectures separate because their infrastructure ownership, operational responsibilities and failure modes differ.

## Two inference architecture tracks

### A. Self-hosted LLM/SLM

We own the model runtime and the infrastructure required to execute it.

Initial reference stack:
- NVIDIA GPU compute
- Kubernetes on Amazon EKS
- vLLM as the initial serving runtime
- Model artifact delivery and caching
- Inference API exposure and traffic management
- GPU and serving observability
- Capacity, reliability and FinOps

Reference architectures: [Self-hosted inference](infrastructure-runtime/reference-architectures/self-hosted/README.md)

Initial implementation: [EKS + vLLM lab](infrastructure-runtime/labs/eks-vllm/README.md)

### B. API-based LLM/SLM

We consume managed model APIs. The provider owns model hosting, GPU infrastructure and serving runtime. We own the integration and the controls around consumption.

Initial reference stack:
- Amazon Bedrock
- Application and service identity
- Model access policies and guardrails
- API gateway, routing and provider integration
- Quotas, throttling and usage controls
- Latency, availability, token usage and cost observability
- Resilience, fallback and provider portability

Reference architectures: [API-based inference](infrastructure-runtime/reference-architectures/api-based/README.md)

## Shared platform capabilities

The following capabilities apply to both tracks, with implementation details adapted to each model:

- Identity, authentication and authorization
- Policy, security and governance
- API contracts and traffic management
- Observability and service-level objectives
- Evaluation and quality measurement
- Reliability, incident response and FinOps

See [Infrastructure Runtime](infrastructure-runtime/README.md).

## Architecture selection

Choose self-hosted inference when control over model weights, runtime configuration, GPU scheduling, data locality or sustained workload economics justifies operating the serving stack.

Choose managed APIs when speed to market, access to provider-managed models, reduced infrastructure operations or variable demand make provider-hosted inference a better fit.

The decision should consider quality, data requirements, latency, throughput, availability, compliance, portability, operational ownership and total cost. Do not assume one model is universally cheaper or more capable.

## Related pillars

- [Model Customization](../model-customization/README.md)
- [AI Agents and Applications](../ai-agents-apps/README.md)
