# Model Infrastructure and Serving

## Purpose
This pillar covers the infrastructure and platform capabilities required to run models and expose inference services reliably at scale.

## Scope
- GPU compute, Kubernetes infrastructure and workload scheduling
- Model storage, loading and data paths
- Serving runtimes such as vLLM, SGLang, Triton and TensorRT-LLM
- Serving platforms such as KServe and Ray Serve
- Inference gateways, traffic management and API security
- Autoscaling, benchmarking, observability, reliability and FinOps

## Repository structure
Implementation work lives under one shared folder:

~~~text
model-infra-and-serving/
├── infrastructure-runtime/
│   ├── capabilities/
│   ├── reference-architectures/
│   ├── labs/
│   │   └── eks-vllm/
│   ├── operations/
│   └── README.md
└── README.md
~~~

The folder groups infrastructure and model runtime engineering into one implementation area. Subdirectories separate reusable capabilities, architecture guidance, hands-on labs and operational practices.

## First reference implementation
**EKS + vLLM GPU inference**

1. Provision or identify a GPU-enabled EKS cluster.
2. Deploy vLLM with a selected model and secure model storage.
3. Expose an OpenAI-compatible inference API.
4. Add GPU and vLLM metrics.
5. Benchmark latency, throughput and concurrency.
6. Add security, autoscaling, resilience and cost controls.

## Related pillars
- [Model Customization](../model-customization/README.md)
- [AI Agents and Applications](../ai-agents-apps/README.md)
