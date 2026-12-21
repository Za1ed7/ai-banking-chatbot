# Security review and limitations

## Implemented safeguards

- Secrets are configured through environment variables; `.env` is excluded from Git.
- A pre-inference check blocks common card-number, CVV/CVC, PIN, password, passport-number-label, and one-time-code patterns.
- Logs contain operational errors and chat identifiers only; prompt and response content are not logged.
- The system prompt prohibits claiming bank access or inventing rates, fees, approval outcomes, or bank-specific rules.
- Fraud response content is deterministic and instructs the user to contact the bank through an official channel.
- Conversation context is in-memory only and can be cleared with `/reset`.

## Known limitations

- Pattern matching cannot detect every possible secret or social-engineering attempt. Users must still avoid sending personal or banking data.
- The LLM can hallucinate, misunderstand a question, or ignore prompt instructions. Generated answers are not authoritative.
- There is no authentication against a bank, no account lookup, no transaction execution, no identity verification, and no integration with payment networks.
- In-memory history is not durable and is not shared across multiple bot processes.
- Telegram and the model endpoint are external services; this prototype does not provide end-to-end bank-grade confidentiality.
- There is no formal security assessment, penetration test, high-availability design, or production incident-response process.

## Production prerequisites

Before any real customer deployment, add threat modelling, data minimisation review, secure secrets management, transport and endpoint hardening, access control, retention controls, audit logging that avoids secrets, human escalation, bank-approved content retrieval, model evaluation, and legal/compliance review. Do not connect this prototype to real banking systems as-is.
