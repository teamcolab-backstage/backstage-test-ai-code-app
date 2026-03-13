# ai-code-app-test

> **Owner:** group:default/guest | **System:** migration team | **Status:** Experimental

An LLM-powered code generation application

## What It Does

An LLM-powered code generation app built with Python and Gradio. Describe what you need in plain English and receive production-ready `python` code.

**Model Backend:** `llama.cpp` — `TheBloke/CodeLlama-13B-Instruct-GGUF`

## Running Locally

```bash
pip install -r requirements.txt
export MODEL_SERVER_URL=http://localhost:8080/v1
export MODEL_NAME=TheBloke/CodeLlama-13B-Instruct-GGUF
export TARGET_LANGUAGE=python
python app.py
# → http://localhost:7860
```

## Configuration

| Env Variable | Description | Default |
|---|---|---|
| `MODEL_SERVER_URL` | LLM server endpoint | `http://localhost:8080/v1` |
| `MODEL_NAME` | Model identifier | `TheBloke/CodeLlama-13B-Instruct-GGUF` |
| `TARGET_LANGUAGE` | Language for code generation | `python` |
| `MAX_TOKENS` | Max tokens per response | `1024` |
| `TEMPERATURE` | Sampling temperature (lower = more deterministic) | `0.2` |

## Deployment

Container: `jfrog.company.com/ai-apps/ai-code-app-test`
Namespace: `development`
