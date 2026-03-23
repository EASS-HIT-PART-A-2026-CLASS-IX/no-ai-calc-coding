# syntax=docker/dockerfile:1.7

FROM python:3.12-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:0.9.14 /uv /uvx /bin/

COPY pyproject.toml uv.lock /app/
COPY shared /app/shared
COPY frontend/pyproject.toml /app/frontend/

RUN uv sync --frozen --no-dev --no-install-project --no-editable --package frontend


FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/app/.venv/bin:$PATH" \
    STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

WORKDIR /app

RUN adduser --disabled-password --gecos "" --home /app --uid 10001 appuser

COPY --from=builder /app/.venv /app/.venv
COPY frontend/main.py frontend/pyproject.toml frontend/README.md /app/

RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8501/_stcore/health')"

CMD ["streamlit", "run", "main.py", "--server.address=0.0.0.0", "--server.port=8501"]
