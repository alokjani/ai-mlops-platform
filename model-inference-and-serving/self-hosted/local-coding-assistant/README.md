# Local Coding Assistant Lab

## Objective

Run a small local coding model on an Intel Mac, put LiteLLM in front of it, and use Mistral Vibe Code CLI as the programming assistant. Export Vibe's OpenTelemetry traces to an OTLP-compatible collector such as LiteLLM Lens.

This is a CPU-only developer lab. It does not use vLLM, NVIDIA GPUs or external tracing services.

## Target hardware

- Intel MacBook Pro (2018 generation)
- 16 GB system memory
- macOS with a supported Ollama release
- Docker Desktop or another Docker Compose implementation for LiteLLM
- Internet access for initial model download and package installation

Ollama's macOS documentation lists Intel x86 support as CPU-only. Expect generation to be slower than on Apple Silicon or a discrete GPU. Keep other memory-heavy applications closed while running the model.

## Architecture

```text
Mistral Vibe Code CLI
        |
        | OpenAI-compatible API
        v
LiteLLM Proxy :4000 (Docker)
        |
        | Ollama API
        v
Ollama :11434 (native macOS)
        |
        v
Qwen2.5-Coder 1.5B (Q4)

```

## Model choice

Start with:

- Ollama model: `qwen2.5-coder:1.5b`
- Approximate model class: 1.5B parameters
- Context target: 4,096 tokens
- Runtime: Ollama on CPU

The 3B variant is an optional experiment, not the default. A 7B model is not recommended as the starting point on a 16 GB Intel Mac because the model, context cache, macOS and developer tools compete for the same memory.

Mistral 5 Nano is not a practical local model for this machine.

## 1. Install Ollama

Install Ollama for macOS from the official download page:

https://ollama.com/download/mac

Launch Ollama, then verify:

```bash
ollama --version
```

Pull and start the model:

```bash
ollama pull qwen2.5-coder:1.5b
ollama run qwen2.5-coder:1.5b
```

At the Ollama prompt, ask it to write a small Python function. Exit with `/bye`.

Verify the local API:

```bash
curl http://localhost:11434/api/tags
```

## 2. Start LiteLLM

From this directory:

```bash
cp .env.example .env
```

Change `LITELLM_MASTER_KEY` in `.env` to a development-only secret, then start the proxy:

```bash
docker compose up -d
docker compose logs -f litellm
```

LiteLLM runs in Docker and reaches the native Ollama service through `host.docker.internal`.

Verify the gateway:

```bash
curl http://localhost:4000/v1/models \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY"
```

Send a test request:

```bash
curl http://localhost:4000/v1/chat/completions \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "local-coder",
    "messages": [
      {"role": "user", "content": "Write a Python function that checks whether a string is a palindrome. Include type hints and two tests."}
    ],
    "temperature": 0.1
  }'
```

## 3. Install Mistral Vibe

Install Vibe using the official instructions:

https://docs.mistral.ai/vibe/code/cli/

For example, with `uv` installed:

```bash
uv tool install --python 3.14 mistral-vibe
vibe --version
```

Copy the example configuration:

```bash
mkdir -p ~/.vibe
cp vibe-config.toml.example ~/.vibe/config.toml
```

The config points Vibe to LiteLLM's OpenAI-compatible endpoint and uses the `local-coder` alias. It does not require a Mistral API key for local inference.

Set the gateway key in your shell before launching Vibe:

```bash
export LITELLM_API_KEY="replace-with-the-same-key-from-.env"
```

Start Vibe inside the sample project:

```bash
cd examples/tiny-python-app
vibe
```

## 4. Try a programming task

Ask Vibe:

> Add a function that returns the most frequent word in a sentence. Ignore case and punctuation. Add tests for empty input, repeated words and ties. Run the test suite and explain the changes.

Review the proposed edits and shell commands. Run the tests yourself:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
python -m pytest
```

## Troubleshooting

| Symptom | Check |
|---|---|
| Slow generation | CPU-only inference is expected on Intel. Use the 1.5B model and a short context. |
| Ollama API unavailable | Confirm the Ollama app is running and `curl http://localhost:11434/api/tags` works. |
| LiteLLM cannot reach Ollama | Keep `host.docker.internal` in the container config. Do not use `localhost` from inside the LiteLLM container. |
| Vibe authentication error | Ensure `LITELLM_API_KEY` matches `LITELLM_MASTER_KEY`. |
| Model not found | Pull the model with Ollama and confirm the alias in LiteLLM and Vibe is `local-coder`. |
| No trace in Lens | Confirm the OTLP ingest URL, protocol, authentication and collector reachability. Restart Vibe after config changes. |

## Security boundaries

- Keep Ollama and LiteLLM bound to localhost.
- Use a development-only LiteLLM key.
- Do not expose either service to the internet.
- Keep telemetry redaction set to strict.
- Treat prompts, completions and tool results as sensitive data.
- Review Vibe's proposed commands and file edits before approval.

## What this lab demonstrates

- CPU-only local inference on commodity developer hardware.
- A stable OpenAI-compatible gateway in front of a local runtime.
- A coding agent using a local model.
- A clear separation between local inference and observability export.

## Out of scope

- Production inference serving.
- GPU acceleration and vLLM.
- Multi-user authentication and authorization.
- Model quality benchmarking.
