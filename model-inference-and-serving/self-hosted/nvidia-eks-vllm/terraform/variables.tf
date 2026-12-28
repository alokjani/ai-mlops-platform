variable "aws_region" {
  description = "AWS region in which to create the lab."
  type        = string
  default     = "ap-south-1"
}

variable "name" {
  description = "Prefix used for lab resources."
  type        = string
  default     = "ai-mlops-vllm"
}

variable "kubernetes_version" {
  description = "EKS Kubernetes version supported by the selected EKS module and AWS region."
  type        = string
}

variable "vpc_cidr" {
  description = "CIDR block for the lab VPC."
  type        = string
  default     = "10.40.0.0/16"
}

variable "gpu_instance_type" {
  description = "GPU instance type for the managed node group. Confirm regional availability and quota."
  type        = string
  default     = "g5.xlarge"
}

variable "gpu_min_size" {
  description = "Minimum GPU nodes. Zero allows scale-to-zero when no workload is scheduled."
  type        = number
  default     = 0
}

variable "gpu_desired_size" {
  description = "Initial desired GPU node count."
  type        = number
  default     = 1
}

variable "gpu_max_size" {
  description = "Maximum GPU nodes in the managed node group."
  type        = number
  default     = 2
}

variable "tags" {
  description = "Additional tags applied to lab resources."
  type        = map(string)
  default     = {}
}

variable "cluster_endpoint_public_access_cidrs" {
  description = "Trusted public CIDR ranges allowed to reach the EKS Kubernetes API endpoint."
  type        = list(string)

  validation {
    condition     = length(var.cluster_endpoint_public_access_cidrs) > 0 && alltrue([for cidr in var.cluster_endpoint_public_access_cidrs : can(cidrhost(cidr, 0))])
    error_message = "Provide at least one valid trusted CIDR range. Avoid 0.0.0.0/0."
  }
}
