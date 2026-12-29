# Local Coding Assistant Lab

## Objective

Build a local programming workflow using an open-weight model, vLLM, LiteLLM and Mistral Vibe Code CLI. Add OpenTelemetry traces to LiteLLM Lens so model requests and coding-agent activity can be inspected.

The lab separates three concerns:

- **Inference:** vLLM serves the model on the developer workstation.
- **Gateway:** LiteLLM exposes a stable OpenAI-compatible endpoint to coding tools.
- **Developer workflow and observability:** Vibe edits a small Python project; OpenTelemetry exports agent traces to LiteLLM Lens.

No hosted model API is required for inference. Lens is an optional observability destination and can run separately or be accessed through a connected LiteLLM deployment.

## Architecture

```text
Mistral Vibe Code CLI
        |
        | OpenAI-compatible API
        v
LiteLLM Proxy :4000
        |
        | OpenAI-compatible API
        v
vLLM :8000
        |
        v
Local open-weight model

Vibe agent/model/tool spans -----------------> LiteLLM Lens
LiteLLM request spans (optional OTEL) -------> OTLP endpoint
```

## Components

| Component | Responsibility |
|---|---|
| vLLM | Local GPU inference and OpenAI-compatible model API |
| LiteLLM Proxy | Stable model alias, gateway boundary and request-level telemetry |
| Mistral Vibe CLI | Coding agent that reads and edits a local project |
| LiteLLM Lens | Trace exploration and investigation of coding sessions |

## Model profiles

The default profile is intentionally small:

- Model: `Qwen/Qwen2.5-Coder-3B-Instruct`
- Served alias: `local-coder`
- Context length: 8,192 tokens

To try the model in the referenced setup, set:

```bash
MODEL_ID=mistralai/NemoChonk-Nano-95B-A7B-Preview
MAX_MODEL_LEN=32768
```

**Hardware warning:** Mistral 5 Nano is a 95B-total-parameter MoE model with 6.7B active parameters. Its published open-weight checkpoint is approximately 58 GiB before runtime overhead and KV cache. It is not a laptop-sized model. Confirm the checkpoint, vLLM version, GPU memory, CUDA compatibility and model license before using this profile. A single GPU with enough memory or a supported multi-GPU setup is required.

The default small model is for validating the workflow, not a claim that it matches Nano's coding quality.

## Prerequisites

- Linux workstation with an NVIDIA GPU, a compatible NVIDIA driver and Docker Engine.
- Docker Compose v2.
- Enough GPU memory for the selected model.
- Python 3.11+ for the sample project.
- `uv` and Mistral Vibe CLI.
- A LiteLLM Lens endpoint and a dedicated tracing key if you want trace visualization.

This lab targets NVIDIA/CUDA. It does not provision cloud infrastructure.

## Quick start

### 1. Configure the model and gateway

```bash
cp .env.example .env
```

The defaults use the small Qwen coder model. Change `MODEL_ID` only after checking hardware and model support.

Edit `.env` and set a local development gateway key. Do not commit `.env`.

### 2. Start inference and the gateway

```bash
docker compose up -d
docker compose ps
docker compose logs -f vllm
```

The first startup downloads model weights. The vLLM API is bound to localhost on port 8000. LiteLLM is bound to localhost on port 4000.

### 3. Verify the model endpoint

```bash
curl http://localhost:4000/v1/models \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY"
```

Send a test completion:

```bash
curl http://localhost:4000/v1/chat/completions \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "local-coder",
    "messages": [
      {"role": "user", "content": "Write a Python function to check whether a string is a palindrome. Include type hints."}
    ],
    "temperature": 0.1
  }'
```

### 4. Configure Mistral Vibe

Install Vibe using the official installation instructions. Copy `vibe-config.toml.example` into `~/.vibe/config.toml` and adjust the Lens endpoint if required.

Set the gateway key in your shell before starting Vibe:

```bash
export LITELLM_API_KEY="$LITELLM_MASTER_KEY"
```

The example config points Vibe to LiteLLM at `http://localhost:4000/v1` and selects the `local-coder` model alias.

Vibe's OpenTelemetry settings belong in the user config. The example enables trace export and uses strict redaction. Configure a Lens tracing endpoint and tracing key using the standard OTLP environment variables for your Lens deployment. Keep the tracing key separate from the model/gateway key.

### 5. Run a programming task

```bash
cd examples/tiny-python-app
uv run pytest
vibe
```

Try this task in Vibe:

> Add a function that returns the most frequent word in a sentence. Ignore case and punctuation. Add tests for empty input, repeated words and ties. Run the test suite and explain the changes.

Review the diff and test results before accepting edits.

### 6. Inspect traces in Lens

Open Lens and inspect the new Vibe session. Look for the agent turn, model calls and tool calls. LiteLLM request spans can be exported separately when its OTEL callback is configured.

Vibe traces can include prompts, model responses and tool arguments/results. Keep `otel_redaction = "strict"` for the lab unless you intentionally want to capture more content. Do not send secrets, credentials or sensitive source code to a telemetry backend.

## Configuration files

- `docker-compose.yml`: vLLM and LiteLLM services.
- `litellm-config.yaml`: model alias and gateway configuration.
- `.env.example`: local model and gateway settings.
- `vibe-config.toml.example`: Vibe provider and tracing configuration.

## Troubleshooting

| Symptom | Check |
|---|---|
| vLLM exits during startup | GPU visibility, free VRAM, model compatibility, CUDA/runtime version and model access |
| LiteLLM cannot reach vLLM | Use the Compose service name `vllm`, not localhost, inside the container |
| Vibe returns authentication errors | Confirm `LITELLM_API_KEY` matches `LITELLM_MASTER_KEY` |
| Vibe reports model not found | Confirm the Vibe alias and LiteLLM `model_name` are both `local-coder` |
| No Lens trace appears | Check the OTLP endpoint, tracing key, network reachability and Vibe's redaction/export logs |

## Security boundaries

- Keep inference and gateway ports bound to localhost.
- Use a development-only gateway key.
- Do not expose vLLM or LiteLLM directly to the internet.
- Keep model credentials and Lens tracing credentials separate.
- Treat prompts, completions and tool outputs as potentially sensitive telemetry.
- Vibe's tool permissions still matter. Review proposed shell commands and file edits.

## What this lab demonstrates

- Running a local model behind an OpenAI-compatible API.
- Decoupling coding tools from the inference runtime with a gateway.
- Switching model weights without changing the coding client alias.
- Capturing coding-agent and model-call traces.
- Reviewing model output and tests before accepting code changes.

## Out of scope

- Production multi-user authentication and authorization.
- GPU autoscaling or multi-node inference.
- Model quality benchmarking and evaluation gates.
- Long-term model cache and artifact management.
- Production secrets management, policy enforcement and audit retention.
