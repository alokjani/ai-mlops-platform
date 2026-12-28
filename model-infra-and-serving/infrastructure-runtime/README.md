# Infrastructure Runtime

## Purpose
A single engineering area for the infrastructure and runtime capabilities used to deploy and operate machine-learning inference workloads.

GPU infrastructure, Kubernetes runtime, model serving and operations stay together. Individual capabilities remain separated below this level.

## Capability areas

| Area | Responsibility |
|---|---|
| GPU and compute | GPU node groups, drivers, device plugins, capacity and scheduling |
| Kubernetes runtime | Cluster configuration, workload isolation, storage and networking |
| Model delivery | Model artifacts, access, caching, loading and version selection |
| Inference serving | vLLM, SGLang, Triton, TensorRT-LLM and serving platforms |
| Traffic and API | Endpoint exposure, routing, authentication, quotas and rate limits |
| Observability | GPU, runtime, request, latency and token metrics |
| Operations | Benchmarking, autoscaling, SLOs, resilience and FinOps |

## Planned layout

~~~text
infrastructure-runtime/
├── capabilities/
│   ├── gpu-compute/
│   ├── kubernetes-runtime/
│   ├── model-delivery/
│   ├── inference-serving/
│   ├── traffic-and-api/
│   └── observability/
├── reference-architectures/
├── labs/
│   └── eks-vllm/
├── operations/
└── README.md
~~~

## First lab: EKS + vLLM
See [EKS + vLLM GPU inference](labs/eks-vllm/README.md).

The lab starts with a single-model inference deployment. It will evolve toward a production-oriented platform with repeatable provisioning, secure model delivery, measured performance, observability and operational guardrails.

## Design boundaries
- Model training and fine-tuning belong in [Model Customization](../../../model-customization/README.md).
- RAG ingestion, retrieval and index lifecycle belong in [Model Customization](../../../model-customization/README.md).
- Agent orchestration and application workflows belong in [AI Agents and Applications](../../../ai-agents-apps/README.md).
- This folder owns the compute and runtime path that executes inference.
