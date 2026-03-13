# ── Stage 1: builder ─────────────────────────────────────────────────────────
FROM python:3.11-slim AS builder
WORKDIR /app
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Stage 2: runtime ─────────────────────────────────────────────────────────
FROM python:3.11-slim AS runtime
RUN useradd --uid 1001 --create-home appuser
USER appuser
WORKDIR /home/appuser/app
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
COPY --chown=appuser:appuser . .

ENV MODEL_SERVER_URL="http://localhost:8080/v1"
ENV MODEL_NAME="TheBloke/CodeLlama-13B-Instruct-GGUF"
ENV TARGET_LANGUAGE="python"

EXPOSE 7860
HEALTHCHECK --interval=30s --timeout=10s CMD curl -f http://localhost:7860/ || exit 1
ENTRYPOINT ["python", "app.py"]
