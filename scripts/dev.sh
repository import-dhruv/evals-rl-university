#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "Starting API on :8000 and web on :3000 (Ctrl-C to stop both)"
(
  cd "$ROOT/backend"
  python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
) &
API_PID=$!
(
  cd "$ROOT/frontend"
  npm run dev
) &
WEB_PID=$!

trap 'kill $API_PID $WEB_PID 2>/dev/null || true' EXIT
wait
