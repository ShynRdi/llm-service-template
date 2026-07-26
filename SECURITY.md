# Security Policy

## Reporting a vulnerability

Please do not report vulnerabilities in public issues. Use GitHub's private
security advisory feature for this repository.

Include a clear description, affected version, reproduction steps and potential
impact. Do not include real API keys, private prompts, customer data or internal URLs.

## Supported versions

Security fixes are applied to the latest release and the `main` branch.

## Deployment responsibility

This template is a foundation, not a managed security service. Before production use:

- enable authentication;
- terminate TLS at a trusted reverse proxy or ingress;
- store secrets in a secret manager;
- restrict CORS origins;
- enforce request and provider quotas;
- avoid logging prompts or model responses unless explicitly required;
- review provider data-retention policies;
- run containers with least privilege;
- monitor dependencies and security alerts.
