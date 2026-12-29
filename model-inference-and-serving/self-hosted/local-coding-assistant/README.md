# Local Coding Assistant Lab

## Objective

Run a small local coding model on an Intel Mac, put LiteLLM in front of it, and use Mistral Vibe Code CLI as the programming assistant.

This is a CPU-only developer lab. It does not use vLLM, NVIDIA GPUs or external tracing services.

## Target hardware

- Intel MacBook Pro (2018 generation)
- 16 GB system memory
- macOS with a supported Ollama release
- Docker Desktop or another Docker Compose implementation for LiteLLM
- Internet access for initial model download and package installation

Ollama's macOS Intel support is CPU-only. Expect generation to be slower than on Apple Silicon or a discrete GPU. Keep other memory-heavy applications closed while running the model.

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
Qwen2.5-Coder 1.5B (32K context)
```

## Model choice

Start with:

- Ollama base model: `qwen2.5-coder:1.5b`
- Local Ollama model created for this lab: `qwen2.5-coder:1.5b-32k`
- Context window: 32,768 tokens
- Runtime: Ollama on CPU

The Vibe model preset declares `max_context_length = 32768` and `auto_compact_threshold = 20000`. Keep these values aligned with the Ollama model's `num_ctx` setting. The larger context gives Vibe enough room for its system prompt, tool definitions and compaction prompt.

A 32K context uses more memory than Ollama's default. On a 16 GB Intel Mac, close memory-heavy applications and start with this 1.5B model. If the machine starts swapping heavily, stop the model and reduce concurrent workloads. The 3B variant is an optional experiment, not the default. A 7B model is not recommended.

## 1. Install Ollama and prepare the model

Install Ollama for macOS:

https://ollama.com/download/mac

Launch Ollama, then verify:

```bash
ollama --version
```

Pull the base model:

```bash
ollama pull qwen2.5-coder:1.5b
```

From this directory, create a model variant with a 32K context window:

```bash
ollama create qwen2.5-coder:1.5b-32k -f Modelfile
```

The `Modelfile` sets `num_ctx` to 32,768. This is important because increasing Vibe's configured context alone does not increase the context Ollama allocates.

Test the model:

```bash
ollama run qwen2.5-coder:1.5b-32k
```

Ask it to write a small Python function. Exit with `/bye`.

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

## 3. Test inference before starting Vibe

Run these two tests independently. They help identify whether a delay comes from the model runtime, the LiteLLM gateway or Vibe's agent workflow.

### Test the Qwen model directly through Ollama

This bypasses LiteLLM and Vibe:

```bash
time ollama run qwen2.5-coder:1.5b-32k "Print Hello World in Python. Return only the code."
```

Expected response:

```python
print("Hello World")
```

Record the elapsed time reported by the `time` command. The first request can take longer if Ollama needs to load the model into memory.

### Test directly through LiteLLM

Make sure the LiteLLM proxy is running and `LITELLM_API_KEY` is set in the current shell to the same value as `LITELLM_MASTER_KEY` in `.env`:

```bash
export LITELLM_API_KEY="replace-with-the-same-key-from-.env"
```

Then send a small request through the OpenAI-compatible endpoint:

```bash
time curl -s http://localhost:4000/v1/chat/completions \
  -H "Authorization: Bearer $LITELLM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "local-coder",
    "messages": [{"role": "user", "content": "Print Hello World in Python. Return only code."}],
    "max_tokens": 100
  }'
```

Compare the elapsed time with the direct Ollama test. If both are fast but Vibe is slow, investigate Vibe's system prompt, tool definitions, enabled integrations and agent tool-calling behavior before changing the model or gateway.

## 4. Install Mistral Vibe with uv

Keep Vibe and its Python dependencies isolated in this lab's project environment. Do not install it globally with `uv tool install`.

Install uv if it is not already available:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

From the lab directory, initialize the project and add Vibe:

```bash
uv init --bare
uv add mistral-vibe
uv sync
```

Commit `pyproject.toml` and `uv.lock` so the environment can be recreated with the same resolved dependency versions.

Copy the example Vibe configuration:

```bash
mkdir -p ~/.vibe
cp vibe-config.toml.example ~/.vibe/config.toml
```

The example config sets Vibe's `max_context_length` to 32,768 and `auto_compact_threshold` to 20,000. Keep this aligned with the Ollama model's `num_ctx` setting.

Set the gateway key in your shell before launching Vibe:

```bash
export LITELLM_API_KEY="replace-with-the-same-key-from-.env"
```

Start Vibe from the lab root, targeting the sample application directory as the working directory:

```bash
uv run vibe --help
cd examples/tiny-python-app
uv run --project ../.. vibe
```

The sample application lives at `examples/tiny-python-app/`. Vibe starts in that directory so it can inspect and edit the sample project's files. Run Vibe through `uv run` each time to use the lab's locked project environment.

## 5. Try a programming task

Ask Vibe:

> Add a function that returns the most frequent word in a sentence. Ignore case and punctuation. Add tests for empty input, repeated words and ties. Run the test suite and explain the changes.

Review the proposed edits and shell commands. Run the sample project's tests from its directory:

```bash
cd examples/tiny-python-app
uv sync --project ../..
uv run --project ../.. pytest
```

The sample project's `pyproject.toml` declares pytest as a development dependency. The root `uv.lock` manages the Vibe environment, while the sample app remains a small target project for the coding agent.

## Troubleshooting

| Symptom | Check |
|---|---|
| Vibe says context is too small | Confirm `max_context_length = 32768` and `auto_compact_threshold = 20000` in `~/.vibe/config.toml`. Check that the active Ollama model also has a 32K context. |
| Ollama model has too little context | Recreate the model using the included `Modelfile` and verify you are running `qwen2.5-coder:1.5b-32k`. |
| Slow generation or memory pressure | CPU-only inference and 32K context use resources. Close memory-heavy apps and avoid running other large workloads. |
| Ollama API unavailable | Confirm the Ollama app is running and `curl http://localhost:11434/api/tags` works. |
| LiteLLM cannot reach Ollama | Keep `host.docker.internal` in the container config. Do not use `localhost` from inside the LiteLLM container. |
| Vibe authentication error | Ensure `LITELLM_API_KEY` matches `LITELLM_MASTER_KEY`. |
| Model not found | Confirm the custom Ollama model exists and LiteLLM references `qwen2.5-coder:1.5b-32k`. |
| Sample directory missing | Confirm `examples/tiny-python-app/` exists in the lab checkout. Run `git pull` to get the restored sample files. |

## Security boundaries

- Keep Ollama and LiteLLM bound to localhost.
- Use a development-only LiteLLM key.
- Do not expose either service to the internet.
- Treat prompts, completions and tool results as sensitive data.
- Review Vibe's proposed commands and file edits before approval.

## What this lab demonstrates

- CPU-only local inference on commodity developer hardware.
- A stable OpenAI-compatible gateway in front of a local runtime.
- A coding agent using a local model.

## Out of scope

- Production inference serving.
- GPU acceleration and vLLM.
- Multi-user authentication and authorization.
- Model quality benchmarking.
