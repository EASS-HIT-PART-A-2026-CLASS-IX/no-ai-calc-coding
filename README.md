# Calculator Stack

This repo ships as a two-container stack:

- `backend`: FastAPI service on port `8000`
- `frontend`: Streamlit UI on port `8501`

## Run with Docker Compose

```bash
cp .env.example .env
docker compose up --build -d
```

Then open:

- Frontend: `http://localhost:8501`
- Backend docs: `http://localhost:8000/docs`

## Configuration

The root `.env` file can override:

- `BACKEND_PORT`
- `FRONTEND_PORT`
- `API_BASE_URL`

Leave `API_BASE_URL` as `http://backend:8000` unless the frontend should target a different API endpoint.

## Shared Models

The calculator request and response schemas live in `shared/calculator_models/`.
Both services import those Pydantic models directly, so the payload shape has a single source of truth.

## Operational Defaults

- Workspace-locked dependencies via root `uv.lock`
- Non-root containers
- Healthchecks for both services
- `restart: unless-stopped` in Compose
