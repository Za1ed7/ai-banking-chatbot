# Model and training notes

## Model path represented in the source material

The reports describe a Mistral 7B family model exposed through Ollama, with the historical model identifier `mistral:7b-instruct-q4_0`. The clean implementation uses the configurable `OLLAMA_MODEL` setting and defaults to `mistral`; select a tag that is actually installed in the local Ollama instance (`ollama list`).

## Fine-tuning claims in the reports

The reports mention a dataset named `Finance-Instruct-500k`, LoRA fine-tuning, 4-bit quantization, a learning-rate range of `2e-5` to `5e-5`, 1–3 epochs, and a batch size of 8–16 under the stated GPU-memory assumption. These values are recorded as reported project notes, not as verified training results.

The supplied files do not contain:

- the actual dataset files or an authenticated dataset source/license;
- a reproducible training or preprocessing script;
- a LoRA adapter or model checkpoint;
- a machine-readable training configuration;
- raw evaluation samples, a test split, or reproducible evaluation metrics.

A loss-curve image appears in the supplied material, but without the training script, source data, logs, or model weights it cannot independently establish that a specific model was trained. The chart is therefore not included as evidence in this repository.

## Current repository behavior

This application uses an already available Ollama model for local inference. It does not fine-tune or download training data. The README and code deliberately avoid claiming that the deployed model is fine-tuned.

## Reproducible future training work

A genuine fine-tuning experiment should publish the dataset provenance and license, preprocessing and split code, base model revision, tokenizer revision, training framework and versions, full hyperparameters, random seeds, hardware details, training logs, held-out evaluation results, and adapter/checkpoint hashes. Do not publish private or licensed training data without permission.
