# Contributing

Contributions are welcome. This repository is intended to remain a small,
provider-neutral and production-oriented foundation for LLM-backed APIs.

## Before opening a pull request

- Search existing issues and pull requests.
- Keep changes focused and reusable.
- Do not commit secrets, private URLs, prompts containing customer data or provider credentials.
- Avoid adding frameworks unless they solve a demonstrated template-level need.
- Preserve the separation between API routes, application services and provider clients.
- Update configuration examples and documentation when behaviour changes.

## Local development

```bash
cp .env.example .env
uv sync
uv run ruff check .
uv run ruff format --check .
uv run mypy app
uv run pytest
```

## Branches and commits

Use descriptive names such as `fix/readiness-timeout`, `feature/streaming-example`
or `docs/custom-provider`. Write clear commit messages and avoid unrelated changes
in one pull request.

## Pull requests

Explain the motivation, implementation, validation and any security or compatibility
impact. New behaviour should include tests. Breaking API or environment changes must
be called out explicitly.
