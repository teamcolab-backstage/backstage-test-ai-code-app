"""
ai-code-app-test — LLM Code Generation Application
Model Server: llama.cpp | Model: TheBloke/CodeLlama-13B-Instruct-GGUF
Target Language: python
"""

import os
import gradio as gr
from openai import OpenAI

# ── Configuration ────────────────────────────────────────────────────────────
MODEL_SERVER_URL = os.getenv("MODEL_SERVER_URL", "http://localhost:8080/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "TheBloke/CodeLlama-13B-Instruct-GGUF")
TARGET_LANG = os.getenv("TARGET_LANGUAGE", "python")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1024"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.2"))  # Low temp for code

SYSTEM_PROMPT = f"""You are an expert {TARGET_LANG} programmer.
Generate clean, production-ready {TARGET_LANG} code from the user's natural language description.
- Include docstrings and type hints where applicable
- Follow idiomatic {TARGET_LANG} conventions
- Add brief inline comments for non-obvious logic
- Return ONLY the code, no extra explanation unless asked
"""

# ── OpenAI-compatible client ──────────────────────────────────────────────────
client = OpenAI(base_url=MODEL_SERVER_URL, api_key="not-required")


def generate_code(prompt: str, language_override: str) -> str:
    """Call the LLM and return generated code."""
    if not prompt.strip():
        return "⚠️ Please describe what code you want to generate."
    lang = language_override or TARGET_LANG
    system = SYSTEM_PROMPT.replace(TARGET_LANG, lang)
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
        )
        return response.choices[0].message.content or ""
    except Exception as exc:
        return f"❌ Error: {exc}"


# ── Gradio UI ─────────────────────────────────────────────────────────────────
with gr.Blocks(title="ai-code-app-test", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 💻 ai-code-app-test")
    gr.Markdown(f"**Model:** `{MODEL_NAME}` via **llama.cpp**")

    with gr.Row():
        with gr.Column(scale=1):
            language = gr.Dropdown(
                choices=["python", "java", "typescript", "go", "rust"],
                value=TARGET_LANG,
                label="Programming Language",
            )
            prompt_box = gr.Textbox(
                lines=6,
                placeholder="Describe the code you want to generate…\n\nExample: Write a function that reads a CSV file and returns rows where column 'age' > 30",
                label="Natural Language Description",
            )
            generate_btn = gr.Button("⚡ Generate Code", variant="primary")

        with gr.Column(scale=1):
            output_box = gr.Code(
                label="Generated Code",
                language="python",
                interactive=True,
            )

    generate_btn.click(generate_code, inputs=[prompt_box, language], outputs=output_box)
    language.change(lambda lang: gr.Code(language=lang), inputs=language, outputs=output_box)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
