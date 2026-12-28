# AI MLOps Platform

An engineering repository for building and operating AI platforms across three areas.

## Pillars

### 1. Model Infrastructure and Serving
GPU infrastructure, Kubernetes runtime, model delivery, inference serving, traffic management, observability and operations.

Start here: [Infrastructure Runtime](model-infra-and-serving/infrastructure-runtime/README.md)

### 2. Model Customization
Fine-tuning and retrieval-augmented generation (RAG). Covers adapting model behaviour and connecting models to external knowledge.

[Explore Model Customization](model-customization/README.md)

### 3. AI Agents and Applications
Single agents, multi-agent systems, agent runtimes, tool integration, evaluation and AI-powered applications.

[Explore AI Agents and Applications](ai-agents-apps/README.md)

## Architecture relationship
- Infrastructure and serving execute models and expose inference APIs.
- Model customization produces model adapters and retrieval indexes.
- Agents and applications consume inference and customization capabilities.

## Repository approach
Each pillar contains reference architectures, implementation labs, engineering decisions and operational guidance. Labs start small and gain production capabilities through explicit stages.
