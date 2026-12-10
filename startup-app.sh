#!/usr/bin/env bash
set -euo pipefail

# Run FastAPI backend from the backend/ directory
# PORT is provided by the hosting environment; default to 8000 locally.
cd backend

PORT="${PORT:-8000}"

exec uvicorn main:app --host 0.0.0.0 --port "$PORT"
