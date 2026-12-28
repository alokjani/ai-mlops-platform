# Model Inference and Serving

## Purpose

This pillar covers the architectures, infrastructure and platform capabilities required to expose and operate model inference reliably at scale.

It is organized around two operating models. Keep their reference architectures separate because infrastructure ownership, operational responsibilities and failure modes differ.

## Architecture families

### 1. Self-hosted inference

The platform team operates the model runtime and the infrastructure required to serve it.

Initial implementation:
- NVIDIA GPU compute on Amazon EKS
- vLLM serving runtime
- Model artifact delivery and caching
- GPU scheduling and inference workload isolation
- Inference API exposure and traffic management
- GPU and serving observability
- Capacity, reliability and FinOps

Explore [Self-hosted inference](self-hosted/README.md) and the [NVIDIA EKS + vLLM implementation](self-hosted/nvidia-eks-vllm/README.md).

### 2. Managed API-based inference

The provider operates model hosting, accelerator infrastructure and the serving runtime. The platform team owns the integration and controls around consumption.

Initial reference:
- Amazon Bedrock
- Workload identity and API authorization
- Model access policies and guardrails
- Provider integration and model routing
- Quotas, throttling and usage controls
- Latency, availability, token usage and cost observability
- Resilience, fallback and provider portability

Explore [Managed API-based inference](managed-api-based/README.md) and the [Amazon Bedrock reference](managed-api-based/amazon-bedrock/README.md).

## Shared capabilities

Both architecture families need identity, security and governance, traffic management, observability, evaluation, reliability and FinOps. Their implementation differs by operating model.

See [Shared capabilities](shared-capabilities/README.md).

## Architecture selection

Choose self-hosted inference when control over model weights, runtime configuration, GPU scheduling, data locality or sustained workload economics justifies operating the serving stack.

Choose managed APIs when speed to market, access to provider-managed models, reduced infrastructure operations or variable demand make provider-hosted inference a better fit.

Evaluate quality, data requirements, latency, throughput, availability, compliance, portability, operational ownership and total cost. Do not assume one model is universally cheaper or more capable.

## Related pillars

- [Model Customization](../model-customization/README.md)
- [AI Agents and Applications](../ai-agents-apps/README.md)
