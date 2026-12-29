# Self-hosted Inference

## Objective

Define architectures where the platform team operates the model runtime and the infrastructure required to serve it.

## Implementations

### Local development

[Open the Local Coding Assistant Lab](local-coding-assistant/README.md).

This lab runs a local model with vLLM, exposes it through LiteLLM, connects Mistral Vibe Code CLI for programming tasks, and exports OpenTelemetry traces to LiteLLM Lens.

### Kubernetes deployment

The first infrastructure implementation combines NVIDIA GPU infrastructure, Amazon EKS and vLLM.

[Open the NVIDIA EKS + vLLM implementation](nvidia-eks-vllm/README.md).

## Ownership boundary

The platform team owns:
- GPU infrastructure, drivers and device plugins
- Kubernetes cluster and workload scheduling
- Model artifact access, distribution and caching
- Serving runtime deployment and configuration
- Scaling, upgrades, capacity and performance
- Runtime security, observability and incident response

Model developers own model selection, model-specific configuration and quality validation in partnership with the platform team.

## Implementations to add

- NVIDIA GPU on EKS with vLLM
- NVIDIA GPU on EKS with SGLang
- NVIDIA GPU on Kubernetes with Triton
- NVIDIA GPU infrastructure from specialist providers
- AMD ROCm-based inference
- Multi-GPU and distributed inference
- Multi-model and multi-tenant inference platforms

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

This architecture family does not prescribe one serving runtime or infrastructure provider for every workload. Select and benchmark implementations against model compatibility, hardware, workload and operational requirements.
