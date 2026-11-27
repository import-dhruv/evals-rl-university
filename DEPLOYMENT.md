# Deployment record

## Live URLs

| Component | URL | Vercel project | Repo root directory |
|---|---|---|---|
| Web (Next.js 14) | https://evals-rl-university-web.vercel.app | `evals-rl-university-web` | `frontend` |
| API (FastAPI) | https://evals-rl-university-api.vercel.app | `evals-rl-university-api` | `backend` |

Repository: https://github.com/import-dhruv/evals-rl-university (branch `main`, pushes auto-deploy both projects). Both Vercel projects have their **Root Directory** explicitly set (`frontend` and `backend` respectively) so Git-triggered builds use the right subdirectory, not the repository root.

## How it is wired

1. Vercel detects the FastAPI preset for `backend/` from `requirements.txt` and loads `app/main.py:app` using Python 3.12 (pinned in `backend/.python-version`).
2. `backend/.vercelignore` excludes tests, local DB files, caches and Docker files from the function bundle.
3. `backend/app/main.py` seeds the DB at import time when `VERCEL` is set, because ASGI startup events are not guaranteed on every serverless cold start.
4. `NEXT_PUBLIC_API_URL` is baked into the frontend build and points at the API production URL.
5. API CORS is restricted to the web production origin.

## Environment variables

API project (production):
- `DATABASE_URL=sqlite:////tmp/evals-rl-university.db`
- `CORS_ORIGINS=https://evals-rl-university-web.vercel.app`
- `WORKER_MODE=local`

Web project (production):
- `NEXT_PUBLIC_API_URL=https://evals-rl-university-api.vercel.app`

## Verified after deployment

- `GET /api/health` → 200 `{"status":"ok", ...}`
- Registration/login, curriculum (3 tracks / 20 lessons), papers (23), projects (30)
- Hidden-test grading returns per-test results and records evidence
- Experiment runs return real seeded metrics and series
- Visual endpoints return computed chart data
- Web `/`, `/paths`, `/papers` → 200; built JS contains the correct API URL
- CORS `Access-Control-Allow-Origin` matches the web origin

## Honest caveat about persistence

Vercel serverless functions have an **ephemeral filesystem**. The SQLite database lives in `/tmp` and is recreated and reseeded on cold starts. Accounts, submissions, experiments and evidence therefore persist only while a function instance stays warm; they are not a durable production data store. For durable deployment, set `DATABASE_URL` to a managed PostgreSQL instance (the ORM already supports it via `postgresql+psycopg://...`) and provision object storage for checkpoints. This is a deliberate, documented limitation of the free/serverless demo setup — not a claim of production persistence.

The Python sandbox in the API is still only defence-in-depth. For public untrusted use, move code execution to Vercel Sandbox or a microVM-isolated worker.

## Redeploy manually

```bash
cd backend && vercel deploy --prod --yes
cd ../frontend && vercel deploy --prod --yes
```

Changing an env var:

```bash
vercel env add NAME production --value VALUE --force --yes
```
