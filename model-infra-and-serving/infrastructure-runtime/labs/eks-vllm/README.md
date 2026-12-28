# EKS + vLLM GPU Inference Lab

## Objective
Deploy an open-model inference endpoint on GPU-backed Amazon EKS using vLLM. Establish a repeatable baseline before adding production platform features.

## Target architecture

~~~text
Developer / Client
       |
       v
Inference API endpoint
       |
       v
Kubernetes Service
       |
       v
vLLM deployment (GPU node)
       |
       +---- Model artifacts (S3 or approved model source)
       |
       +---- Prometheus metrics
                    |
                    v
             Grafana dashboards

GPU node metrics <--- DCGM Exporter
~~~

## Initial scope
- GPU-enabled EKS worker capacity
- NVIDIA driver and device-plugin readiness
- vLLM serving one selected model
- OpenAI-compatible chat/completions API
- Kubernetes Service for internal access
- GPU and vLLM metrics collection
- Repeatable smoke test and baseline benchmark

## Prerequisites
- AWS account and permissions to use EKS, EC2 GPU instances, IAM and S3
- EKS cluster with a compatible GPU node group
- NVIDIA device plugin or GPU Operator configured and validated
- kubectl and AWS CLI configured
- A model artifact and permission to use it
- A pinned vLLM container image compatible with the selected model and GPU/CUDA stack

A standard CPU node group is not sufficient. Confirm Kubernetes advertises allocatable nvidia.com/gpu resources before deploying.

## Implementation sequence

### 1. Validate GPU capacity

~~~bash
kubectl get nodes -o wide
kubectl describe nodes | grep -A5 -B2 -i 'nvidia.com/gpu'
kubectl get pods -A | grep -Ei 'nvidia|gpu'
~~~

Acceptance:
- At least one schedulable GPU node is Ready.
- The node advertises the expected allocatable GPU resource.
- NVIDIA device plugin or GPU Operator components are healthy.

### 2. Prepare model delivery
Choose and document one model delivery path:
- Download from an approved model repository using scoped credentials.
- Stage an approved model artifact in S3 and grant workload identity access.
- Mount a pre-populated model volume for the initial lab.

Record model name, revision, artifact location, checksum, licence and access requirements. Do not bake credentials into images or Kubernetes manifests.

### 3. Deploy vLLM
Create a Kubernetes Deployment that:
- Uses a pinned vLLM image, not latest.
- Requests and limits the required GPU resources.
- Sets explicit model, context length and memory-related parameters.
- Uses a readiness probe that reflects server readiness.
- Uses non-root execution where supported.
- Gets model access through workload identity or another approved secret mechanism.
- Keeps credentials out of command-line arguments and logs where possible.

Select the image tag, model and GPU parameters together. Do not treat them as independent defaults.

### 4. Expose the API
Start with an internal ClusterIP Service. Use port-forwarding for the first smoke test. Do not expose an unauthenticated inference endpoint publicly.

### 5. Verify inference
After port-forwarding, check the model endpoint:

~~~bash
curl http://localhost:8000/v1/models
~~~

Then issue a small chat completion request using the OpenAI-compatible API. Keep the model identifier aligned with the vLLM server configuration.

Acceptance:
- The model endpoint responds successfully.
- A smoke test validates response structure.
- GPU utilization confirms inference is running on the GPU.
- Logs show no repeated model-load or CUDA errors.

### 6. Add observability
Collect at minimum:
- GPU utilization, memory usage and temperature
- vLLM request count, failures and queueing
- Time to first token and inter-token latency
- End-to-end request latency
- Input and output token throughput
- Pod restarts, scheduling failures and node pressure

Use DCGM Exporter for GPU metrics and the vLLM metrics endpoint for serving metrics. Connect them to the selected Prometheus/Grafana setup.

### 7. Benchmark
Record:
- Model and model revision
- GPU type and count
- vLLM image tag and configuration
- Prompt and output token distributions
- Concurrency and request rate
- Time to first token, inter-token latency and throughput
- GPU memory use and cost per generated token, where measurable

Do not compare runs unless model, hardware, runtime version and workload are controlled.

## Production hardening backlog
- Model registry, artifact provenance and promotion workflow
- S3 access through workload identity and least privilege
- Authentication, authorization, quotas and rate limiting
- Multi-tenant GPU scheduling and isolation
- Autoscaling based on queue depth and workload signals
- Pod disruption, node failure and zone failure behaviour
- Load testing, capacity models and SLOs
- Dashboards, alerts, runbooks and incident response
- Cost attribution and cost per 1K tokens
- Upgrade, rollback and model-version compatibility tests

## Out of scope for this first lab
- Fine-tuning and adapter training
- RAG ingestion and retrieval
- Agent orchestration
- Public internet exposure
- Production multi-tenant guarantees

## Related documentation
- [Infrastructure Runtime](../../README.md)
- [Model Infrastructure and Serving](../../../README.md)
