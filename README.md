# LLM Service Template

[فارسی](README.fa.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Licence](LICENSE)

A production-oriented, provider-neutral FastAPI foundation for building services on
top of OpenAI-compatible large language model APIs.

It is intentionally **not** an agent framework and is not tied to summarisation,
translation, RAG or any single business use case. Fork it, add a domain service and
keep the transport, provider integration and operational concerns consistent.

## Included

- Async OpenAI-compatible client with lifespan-managed connections
- Generic `POST /v1/generate` endpoint
- Application-service and provider-client separation
- Pydantic settings loaded from environment variables
- Request validation and configurable input limits
- Concurrency protection for upstream LLM calls
- Optional API-key authentication
- Request IDs and JSON or plain-text logging
- Consistent application and provider error responses
- Liveness and provider-aware readiness endpoints
- Restricted CORS configuration
- Non-root, read-only Docker runtime
- Lockfile-ready dependency management with uv
- Pytest, Ruff and mypy configuration
- GitHub Actions CI and CodeQL
- Dependabot, issue forms and pull-request template
- MIT licence, security policy and contribution guide

## Architecture

```text
Client
  -> FastAPI route
  -> GenerationService
  -> OpenAICompatibleClient
  -> OpenAI-compatible provider
```

See [Architecture](docs/ARCHITECTURE.md) and [Customisation](docs/CUSTOMIZATION.md).

## Quick start

Requirements: Python 3.12 or 3.13 and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/ShynRdi/llm-service-template.git
cd llm-service-template
cp .env.example .env
```

Edit `.env` with your provider URL, API key and model, then run:

For a new repository, generate and commit the dependency lockfile once:

```bash
uv lock
```

```bash
uv sync
uv run python -m app
```

Open:

- API documentation: `http://localhost:8000/docs`
- Liveness: `http://localhost:8000/health/live`
- Readiness: `http://localhost:8000/health/ready`

## Docker

```bash
cp .env.example .env
docker compose up --build
```

The Dockerfile contains no application configuration. Runtime configuration is read
from `.env` by Docker Compose and validated by Pydantic Settings.

## Generate text

```bash
curl -X POST http://localhost:8000/v1/generate \
  -H 'Content-Type: application/json' \
  -d '{
    "messages": [
      {"role": "system", "content": "Answer clearly and concisely."},
      {"role": "user", "content": "Explain retrieval-augmented generation."}
    ]
  }'
```

Example response:

```json
{
  "content": "...",
  "model": "configured-model",
  "request_id": "8b41183d-477f-4e22-8dc9-1ea7ec18a615",
  "finish_reason": "stop",
  "usage": {
    "prompt_tokens": 28,
    "completion_tokens": 74,
    "total_tokens": 102
  }
}
```

## Customising the task

This template does not hard-code a system prompt.

The task is defined by the `messages` sent to `POST /v1/generate`.
Change the `system` message to turn the same service into a summarisation,
classification, extraction, rewriting or question-answering API.

No agent framework or code change is required for prompt-only use cases.

## Authentication

For local development authentication is disabled. To enable the built-in API-key
hook:

```env
API_KEY_AUTH_ENABLED=true
SERVICE_API_KEY=replace-with-a-strong-secret
```

Then send `X-API-Key` with generation requests. Replace this hook with JWT, OAuth or
gateway authentication when your deployment requires it.

## Development checks

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy app
uv run pytest
```

Or:

```bash
make check
```

## What this template does not include

Agents, LangChain, LangGraph, retrieval, databases, queues, billing and prompt storage
are deliberately omitted. They are application-specific dependencies, not universal
requirements for an LLM service.

## Production notes

This repository is production-oriented, not a promise that an unchanged clone is
safe for every production environment. Configure authentication, TLS, secret storage,
provider quotas, data retention, observability and scaling for your deployment.
Review [SECURITY.md](SECURITY.md) before exposing the service publicly.

## Licence

Released under the [MIT Licence](LICENSE).
