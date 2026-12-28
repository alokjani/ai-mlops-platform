# Infrastructure Runtime

## Purpose

A single engineering area for the infrastructure and runtime capabilities used to deliver model inference.

It contains two separate reference architecture tracks:
- Self-hosted LLM/SLM, starting with NVIDIA GPU infrastructure and vLLM on EKS.
- API-based LLM/SLM, starting with Amazon Bedrock.

The tracks share platform concerns but have different infrastructure ownership and operational boundaries.

## Repository structure

~~~text
infrastructure-runtime/
├── capabilities/
│   ├── identity-and-access/
│   ├── security-and-governance/
│   ├── api-and-traffic-management/
│   ├── observability-and-evaluation/
│   ├── reliability/
│   └── finops/
├── reference-architectures/
│   ├── self-hosted/
│   │   └── nvidia/
│   └── api-based/
│       └── amazon-bedrock/
├── labs/
│   └── eks-vllm/
└── README.md
~~~

## Track A: Self-hosted inference

We own and operate:
- GPU compute, drivers and Kubernetes scheduling
- Model artifact delivery, caching and loading
- Inference runtime and serving configuration
- Runtime scaling, upgrades and rollback
- GPU and model-serving observability
- Capacity planning, SLOs and cost efficiency

Initial implementation: [EKS + vLLM](labs/eks-vllm/README.md).

## Track B: API-based inference

The provider operates model infrastructure and serving. We own:
- Provider and model selection
- Workload identity and API authorization
- Network connectivity and request controls
- Model access policies and guardrails
- Rate limits, quotas and usage tracking
- Latency, availability, quality and cost observability
- Retry, timeout, circuit-breaker and fallback behaviour

Initial reference: [Amazon Bedrock](reference-architectures/api-based/amazon-bedrock/README.md).

## Shared capability boundaries

Shared capabilities define common platform contracts and patterns. They should not imply identical implementations.

For example, observability for self-hosted inference includes GPU, KV cache and runtime metrics. For managed APIs it focuses on request latency, provider errors, throttling, token usage and model-level quality.

## Architecture selection

Use the decision framework in [Model Infrastructure and Serving](../README.md) to compare control, compliance, workload shape, latency, quality, availability, operational effort and total cost.
