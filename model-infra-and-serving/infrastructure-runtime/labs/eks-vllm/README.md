# EKS + vLLM GPU Inference Lab

## Objective

Deploy an open-model inference endpoint on GPU-backed Amazon EKS using vLLM. Establish a repeatable baseline before adding production platform features.

This lab includes Terraform for the EKS foundation and Kubernetes manifests for the vLLM workload.

## Target architecture

~~~text
Developer / Client
       |
       v
Internal Kubernetes Service
       |
       v
vLLM deployment (GPU node)
       |
       +---- Model artifacts (Hugging Face model hub for initial lab)
       |
       +---- vLLM metrics endpoint

GPU node metrics <--- NVIDIA device plugin / DCGM Exporter (next stage)
~~~

## Repository layout

~~~text
eks-vllm/
├── terraform/
│   ├── versions.tf
│   ├── variables.tf
│   ├── main.tf
│   ├── outputs.tf
│   └── terraform.tfvars.example
├── kubernetes/
│   ├── namespace.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   └── kustomization.yaml
└── README.md
~~~

## Prerequisites

- AWS account with permissions to create VPC, EKS, EC2, IAM and related resources.
- AWS CLI, Terraform 1.6+, kubectl and Helm-compatible network access.
- AWS credentials configured locally.
- GPU instance quota and regional availability for the selected instance type.
- A public IP address or trusted CIDR range for the EKS API allowlist.

The default GPU instance is `g5.xlarge` in `ap-south-1`. Confirm availability and quota before applying. Change the instance type or region in `terraform.tfvars` if needed.

## Stage 1: Provision EKS and GPU capacity

### 1. Configure inputs

~~~bash
cd terraform
cp terraform.tfvars.example terraform.tfvars
~~~

Edit `terraform.tfvars`:
- Set a Kubernetes version currently supported by EKS in your region.
- Replace the example API CIDR with your public IP in `x.x.x.x/32` form.
- Confirm the GPU instance type is available and your account has quota.
- Adjust node counts if required.

The EKS API endpoint is public but restricted to the trusted CIDRs you configure. Do not change the allowlist to `0.0.0.0/0`.

### 2. Initialize and review

~~~bash
terraform init
terraform fmt -check
terraform validate
terraform plan -out=tfplan
~~~

Review the plan and estimated costs before proceeding. The configuration creates a VPC, NAT gateway, EKS control plane, two system nodes and a GPU managed node group.

### 3. Apply

~~~bash
terraform apply tfplan
~~~

### 4. Configure kubectl

~~~bash
aws eks update-kubeconfig --region ap-south-1 --name ai-mlops-vllm
kubectl get nodes -o wide
kubectl get pods -n kube-system
~~~

Verify GPU capacity:

~~~bash
kubectl describe nodes | grep -A5 -B2 -i 'nvidia.com/gpu'
kubectl get pods -n kube-system | grep -i nvidia
~~~

Acceptance:
- EKS system nodes are Ready.
- At least one GPU node is Ready when desired GPU capacity is greater than zero.
- The GPU node advertises allocatable `nvidia.com/gpu`.
- NVIDIA device plugin pods are healthy.

If the GPU node group is configured with desired size zero, increase its desired size before testing the workload.

## Stage 2: Deploy vLLM

From the lab directory:

~~~bash
kubectl apply -k kubernetes/
kubectl get pods -n inference -w
~~~

The deployment uses:
- vLLM OpenAI-compatible server.
- Qwen2.5 3B Instruct as the initial example model.
- One NVIDIA GPU.
- An internal ClusterIP Service.
- An ephemeral model cache for this lab.

The first startup downloads model weights and may take several minutes. The ephemeral cache is lost when the pod is replaced. A later stage will move model delivery to controlled object storage and persistent caching.

### Verify the API

In a separate terminal:

~~~bash
kubectl port-forward -n inference svc/vllm 8000:8000
~~~

Check the model endpoint:

~~~bash
curl http://localhost:8000/v1/models
~~~

Send a chat completion request:

~~~bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen2.5-3b-instruct",
    "messages": [
      {"role": "user", "content": "Explain Kubernetes GPU scheduling in three bullet points."}
    ],
    "temperature": 0.2,
    "max_tokens": 160
  }'
~~~

Acceptance:
- The pod reaches Ready.
- The models endpoint returns the configured served model.
- A chat completion returns a valid response.
- The pod requests one GPU and is scheduled on a GPU node.

## Security notes

- The Kubernetes Service is ClusterIP only. Do not expose it directly to the public internet.
- The EKS API allowlist must contain only trusted operator IP ranges.
- The initial lab does not configure inference API authentication. Keep access limited to the cluster and port-forwarding.
- The initial model download uses a public model repository. Do not put access tokens in manifests or source control.
- Review model licence and acceptable-use terms before using the model.

## Cost and cleanup

GPU instances, EKS control plane, NAT gateway and related resources incur charges. Do not leave the lab running when it is not in use.

To remove the Kubernetes workload:

~~~bash
kubectl delete -k kubernetes/
~~~

To destroy the AWS infrastructure:

~~~bash
cd terraform
terraform destroy
~~~

Confirm the Terraform workspace and AWS account before destroying resources.

## Known limitations

This is a development lab, not a production-ready inference platform:
- No persistent model cache or S3-based model artifact workflow yet.
- No DCGM Exporter, Prometheus or Grafana dashboards yet.
- No ingress, gateway, authentication, quotas or rate limits.
- No autoscaling policy or multi-tenant isolation.
- No load-test baseline, SLOs, alerting or disaster-recovery design.
- No automated Terraform CI or policy checks.

## Next stages

1. Secure model delivery and artifact versioning.
2. GPU and vLLM observability with DCGM Exporter, Prometheus and Grafana.
3. Repeatable load testing and performance baselines.
4. Authentication, quotas, autoscaling, resilience and FinOps.
