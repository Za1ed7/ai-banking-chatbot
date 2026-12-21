# Testing

The unit tests cover the deterministic input-safety layer and the in-memory conversation-history component. They do not call Telegram or Ollama and therefore run offline.

A separate end-to-end test should be performed by configuring a test Telegram bot and a locally installed Ollama model. Verify `/start`, each menu callback, `/reset`, one ordinary financial-literacy query, one out-of-domain query, and safe handling of suspiciously formatted secrets. Do not use real customer data during testing.
