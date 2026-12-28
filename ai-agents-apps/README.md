# AI Agents and Applications

## Purpose

This pillar covers the design, engineering and operation of AI agents and AI-powered applications.

It includes individual agents, multi-agent systems and the application capabilities that connect models to tools, data and business workflows.

## Scope

### Agent foundations
- Agent design patterns and execution loops
- Tool use and structured outputs
- Context, state and memory
- Human-in-the-loop workflows
- Safety, permissions and guardrails

### Single agents
- Engineering and developer productivity agents
- SRE and operations agents
- Research and knowledge agents
- Business workflow agents

### Multi-agent systems
- Collaboration and task delegation
- Orchestration and coordination
- Shared state and inter-agent communication
- Workflow decomposition and failure handling

### Frameworks
- LangGraph
- AutoGen
- CrewAI
- Strands Agents

### Agent runtime
- Tool and API integration
- Identity and access control
- Execution isolation and resource limits
- Session and state management

### Evaluation and operations
- Agent and workflow evaluation
- Tracing and observability
- Reliability and failure analysis
- Cost, latency and quality measurement

## Key questions

- When should a workflow use an agent rather than deterministic automation?
- How should agents use tools and enterprise data safely?
- When does multi-agent collaboration add value?
- How do we evaluate, observe and govern agent behaviour?
- How do we operate agents reliably in production?

## Planned structure

```text
ai-agents-apps/
├── foundations/
├── single-agents/
├── multi-agent-systems/
├── frameworks/
├── agent-runtime/
├── evaluation-and-observability/
├── use-cases/
└── README.md
```

## Related pillars

- [Model Infrastructure and Serving](../model-infra-and-serving/README.md)
- [Model Customization](../model-customization/README.md)
