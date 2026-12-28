# AI MLOps Platform

An engineering repository for designing, building and operating AI platforms.

## Pillars

### 1. Model Infrastructure and Serving
Infrastructure and runtime capabilities for both self-hosted inference and managed model APIs.

[Explore Model Infrastructure and Serving](model-infra-and-serving/README.md)

### 2. Model Customization
Fine-tuning and retrieval-augmented generation (RAG). Covers adapting model behaviour and connecting models to external knowledge.

[Explore Model Customization](model-customization/README.md)

### 3. AI Agents and Applications
Single agents, multi-agent systems, agent runtimes, tool integration, evaluation and AI-powered applications.

[Explore AI Agents and Applications](ai-agents-apps/README.md)

## Inference architecture models

The platform supports two distinct inference models:

1. **Self-hosted inference:** We operate model infrastructure and serving runtimes, initially using NVIDIA GPU infrastructure with Kubernetes and vLLM.
2. **API-based inference:** We consume managed model APIs, initially using Amazon Bedrock as the reference provider.

Shared platform capabilities such as identity, policy, observability, reliability, evaluation and FinOps should be reused where appropriate without hiding the operational differences between the two models.

## Architecture relationship

- Infrastructure and serving execute models and expose inference APIs.
- Model customization produces model adapters and retrieval indexes.
- Agents and applications consume inference and customization capabilities.

Each pillar contains reference architectures, implementation labs, engineering decisions and operational guidance.
