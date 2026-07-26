# Customisation

Create a domain-specific service and route instead of placing business logic inside
`/v1/generate`. Examples include summarisation, translation, extraction and classification.

For a summarisation API:

1. add `app/services/summarisation.py`;
2. add domain request and response schemas;
3. keep the summarisation system prompt inside that service or a dedicated prompt module;
4. expose `POST /v1/summarise`;
5. add behavioural tests for language preservation, faithfulness and long inputs.

Replace `OpenAICompatibleClient` or introduce a protocol when supporting providers
that do not expose an OpenAI-compatible interface.
