# AI Banking Chatbot

**Author:** `Za1ed7`
**Project type:** Educational banking customer-support chatbot
**Language:** Python
**Interface:** Telegram bot
**LLM runtime:** Ollama (local Mistral model)

A single, consolidated project for a Russian-language banking support assistant. It combines deterministic Telegram menu flows with free-form question answering through a locally hosted language model.

## What it does

- Shows a Telegram menu for credit products, mortgages, credit-payment holidays, and fraud-awareness guidance.
- Routes free-text questions to a local Mistral model through Ollama.
- Keeps a small, in-memory conversation context per Telegram chat.
- Blocks obvious attempts to send card numbers, CVV/CVC values, PINs, passwords, or one-time codes to the model.
- Includes safety instructions: it does not claim to be a bank, does not invent rates or eligibility rules, and directs users to official bank channels for account-specific actions.
- Logs operational errors without recording user message text.

## Important scope and model note

This is an educational prototype, not a real bank service and not a production banking system. It cannot access bank accounts, verify transactions, approve credit, or provide binding legal, tax, investment, or lending advice.

The supplied reports describe Mistral 7B and a claimed fine-tuning process using `Finance-Instruct-500k`. They do not include a reproducible training script, the dataset, adapter weights, or a model checkpoint. This repository therefore runs a configurable local Mistral model through Ollama and **does not claim that the included model has been fine-tuned**. See [model and training notes](docs/model-and-training.md).

## Architecture

```text
Telegram user
    |
    v
aiogram 3 Router / handlers
    |                         \
    | menu callbacks            \ free-text question
    v                            v
Deterministic help flows     Input safety checks
                                  |
                                  v
                           Conversation history
                                  |
                                  v
                         Ollama AsyncClient
                                  |
                                  v
                         Local Mistral model
                                  |
                                  v
                         Safe text response
```

## Requirements

- Python 3.10 or newer.
- A Telegram bot token created through Telegram's official bot-management interface.
- Ollama installed and running locally (or a trusted Ollama-compatible endpoint).
- A Mistral model available in Ollama. The default model name is configurable.

## Setup

1. Create and activate a virtual environment.

   **Windows PowerShell**

   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   pip install -e .
   ```

   **Linux / macOS**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   pip install -e .
   ```

2. Start Ollama and pull a Mistral model. Use a model tag that exists in your local Ollama installation:

   ```bash
   ollama pull mistral
   ollama list
   ```

3. Copy `.env.example` to `.env` and set your Telegram token and model name.

   **Windows PowerShell**

   ```powershell
   Copy-Item .env.example .env
   notepad .env
   ```

   **Linux / macOS**

   ```bash
   cp .env.example .env
   $EDITOR .env
   ```

4. Run the installed package:

   ```bash
   python -m bankbot
   ```


## Telegram commands

| Command | Purpose |
|---|---|
| `/start` | Open the main menu |
| `/open_credit` | Credit information menu |
| `/credit_holidays` | Credit-payment holiday information |
| `/scam_phone` | Phone-fraud guidance |
| `/ai_friend` | Ask the AI assistant |
| `/reset` | Clear the in-memory conversation context |
| `/help` | Show available commands and safety notes |

## Tests

Run the unit tests (the tests do not require Telegram credentials or a running Ollama server):

```bash
pytest -q
```

## Privacy and security

- Never send real card details, passwords, PINs, CVV/CVC values, passport data, or one-time codes to this bot.
- Do not put Telegram tokens or other secrets in source control. `.env` is ignored by Git.
- Conversation context is stored only in process memory and disappears when the bot stops. It is not intended as secure persistent storage.
- The bot does not collect or store message text in its application logs.
- For a suspected fraud incident, contact the bank using the official number in its app or on the card. Do not rely on a generated phone number or a chatbot response.

## Evidence and source review

The screenshots in `docs/evidence/` are illustrative captures contained in the supplied project material. They are retained only for interface-flow context; they do not prove model accuracy, current bank product terms, or reproducible model training. The original source listing was incomplete and had undefined runtime objects, so the code in this repository is a clean consolidated implementation rather than a verbatim copy. See [source review](docs/source-review.md).

## Technical references

- [aiogram documentation](https://docs.aiogram.dev/en/latest/dispatcher/index.html)
- [Ollama Python client](https://github.com/ollama/ollama-python)
- [Ollama API documentation](https://docs.ollama.com/api)
