# Architecture

The template uses a deliberately small layered architecture:

```text
HTTP route -> application service -> provider client -> OpenAI-compatible API
```

- `app/api`: HTTP transport, dependencies and route definitions.
- `app/services`: use-case logic and provider error mapping.
- `app/clients`: external provider SDK integration.
- `app/schemas`: public request and response contracts.
- `app/core`: configuration, logging, middleware, security and shared errors.

The template intentionally does not include agents, LangChain, a database, Redis or
a task queue. Add them only when the application has a concrete need.
