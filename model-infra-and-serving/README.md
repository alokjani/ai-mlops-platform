# Model Infrastructure and Serving

## Purpose

This pillar covers the infrastructure and platform capabilities required to run models and expose inference services reliably at scale.

It focuses on how models are deployed, served, secured, scaled, observed and operated.

## Scope

### Infrastructure
- GPU compute and Kubernetes infrastructure
- GPU scheduling, capacity management and workload isolation
- Storage, model loading and data paths
- Networking and inference traffic management

### Serving runtimes
- vLLM
- SGLang
- NVIDIA Triton Inference Server
- TensorRT-LLM

### Serving platforms
- KServe
- Ray Serve
- Inference gateways and serving control planes

### Operations
- Autoscaling and capacity planning
- Performance and concurrency benchmarking
- Observability and reliability engineering
- Security, multi-tenancy and FinOps

## Key questions

- How should GPU workloads be provisioned and scheduled?
- Which serving runtime fits a model and workload?
- How should inference endpoints be exposed and protected?
- How do we manage latency, throughput, availability and cost?
- How do we operate shared, multi-tenant inference infrastructure?

## Planned structure

```text
model-infra-and-serving/
├── infrastructure/
├── serving-runtimes/
├── serving-platform/
├── operations/
└── README.md
```

## Related pillars

- [Model Customization](../model-customization/README.md)
- [AI Agents and Applications](../ai-agents-apps/README.md)
