# Model Customization

## Purpose

This pillar covers methods for adapting foundation models to domain requirements and connecting them to external knowledge.

It has two distinct tracks: fine-tuning and retrieval-augmented generation (RAG).

## Tracks

### Fine-tuning

Fine-tuning changes model behaviour through training.

Topics include:
- Supervised fine-tuning (SFT)
- LoRA and QLoRA
- Preference optimization
- Dataset preparation, validation and quality
- Training pipelines and experiment tracking
- Model and adapter evaluation
- Adapter versioning and lifecycle management

### Retrieval-augmented generation

RAG connects models to external knowledge at inference time.

Topics include:
- Document ingestion and parsing
- Chunking and embedding generation
- Vector, sparse and hybrid retrieval
- Metadata filtering and reranking
- Permission-aware retrieval
- Citations, grounding and abstention
- Retrieval and answer-quality evaluation
- Index freshness and lifecycle management

## Choosing an approach

- Use fine-tuning when the goal is to change or specialize model behaviour.
- Use RAG when the model needs access to current, private or domain-specific knowledge.
- Evaluate prompting as a baseline before introducing either approach.
- Fine-tuning and RAG can be combined when the use case requires both.

## Planned structure

```text
model-customization/
├── decision-framework/
├── fine-tuning/
├── rag/
└── README.md
```

## Related pillars

- [Model Infrastructure and Serving](../model-infra-and-serving/README.md)
- [AI Agents and Applications](../ai-agents-apps/README.md)
