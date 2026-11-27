#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "== Backend tests =="
cd "$ROOT/backend"
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q

echo "== Frontend typecheck + build =="
cd "$ROOT/frontend"
npx tsc --noEmit
npm run build

echo "All checks passed."
