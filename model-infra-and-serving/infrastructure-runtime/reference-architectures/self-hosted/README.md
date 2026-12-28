# Self-hosted LLM/SLM Reference Architectures

## Objective

Define architectures where the platform team operates the model runtime and the infrastructure required to serve it.

## Initial reference: NVIDIA on EKS

~~~text
Client / Application
        |
        v
Inference Gateway / API
        |
        v
Kubernetes Service
        |
        v
vLLM / SGLang / Triton
        |
        v
NVIDIA GPU node pool on EKS
        |
        +---- Model artifacts and cache
        +---- GPU telemetry (DCGM Exporter)
        +---- Runtime and request telemetry
~~~

The initial working lab uses EKS, NVIDIA GPU capacity and vLLM:
[Open EKS + vLLM lab](../../labs/eks-vllm/README.md).

## Ownership boundary

The platform team owns:
- GPU infrastructure, drivers and device plugins
- Kubernetes cluster and workload scheduling
- Model artifact access, distribution and caching
- Serving runtime deployment and configuration
- Scaling, upgrades, capacity and performance
- Runtime security, observability and incident response

Model developers own model selection, model-specific configuration and quality validation in partnership with the platform team.

## Architecture variants to add

- Single-node, single-GPU inference for development
- Multi-GPU inference for larger models
- Distributed inference across GPU nodes
- Multi-model and multi-tenant inference platform
- High-availability inference across availability zones
- Hybrid deployment with private model artifacts and controlled egress

## Design considerations

- GPU type, memory, topology and quota
- Model size, quantization and context length
- Tensor and pipeline parallelism
- Time to first token, inter-token latency and throughput
- KV cache sizing and request scheduling
- Cold-start and model-loading time
- GPU utilization and cost per generated token
- Upgrade, rollback and node failure behaviour
- Data residency, model licensing and supply-chain security

## Non-goals

This architecture does not prescribe one serving runtime for every workload. vLLM is the first implementation. Runtime choice should be benchmarked against model compatibility, hardware, workload and operational requirements.
