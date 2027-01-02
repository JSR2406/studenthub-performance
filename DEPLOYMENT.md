# Reviewer deployment and verification

Status: review-only. This application has a fictional static frontend and an owner-scoped task API. It is not a production student record system, and it does not provide an operational AI assistant, RAG, grades, or external integrations. No live data, database migration or provider request is part of this review.

## Reproduce checks

1. Use Python 3.12 in a fresh environment. From `backend`, run `python -m pip install -r requirements.txt -r requirements-test.txt` and `python -m pytest tests -q`. The suite creates a temporary SQLite DB and sets its own signing key. Do not use real student data. `python -m compileall -q app alembic` verifies syntax.
2. SQL generation only: set `DATABASE_URL=postgresql://synthetic:synthetic@localhost/synthetic` and a new local random `SECRET_KEY`; run `python -m alembic upgrade head --sql`. This does not connect to PostgreSQL and is not a migration rehearsal. Do not execute the emitted SQL against a real database until migration and backup/restore have been independently rehearsed.
3. From `studenthub-complete`, use Node 22, run `npm ci`, `npm run build`, `npx --no-install tsc --noEmit`; start the local preview on loopback port 43129 and run `node tests/smoke.mjs`.

## Release evidence / gap fixed

Exact prior head 04f7589610110f348cb52bbd78ed849aa84f5e5c: [CI run 53148283116](https://github.com/JSR2406/studenthub-performance/actions/runs/53148283116). Frontend build/typecheck/smoke passed; backend collection failed due to missing greenlet required by SQLAlchemy asyncio. The runtime dependency now explicitly requests the asyncio extra and SQLAlchemy 2.x, which matches the async engine/sessionmaker used in `backend/app/db/session.py`. New exact-head CI status must be checked before claiming a pass.

## Remaining gates

- Stage PostgreSQL schema migration and restore; no SQL downgrade or data deletion on real DBs.
- Verify auth rate limits and session revocation, configure explicit CORS and per-environment signing keys. There are no default administrator credentials; never create one using a published password.
- Build an authenticated real UI/API flow and test with separate synthetic identities; this frontend is intentionally static.
- AI/RAG/OAuth/WebSocket provider paths remain fail closed. Add private evidence retrieval, owner-filtered citations, opt-in telemetry and evaluation only when requirements and access controls are established.
- Dependency/security and privacy review, backup/restore, load/soak, and separately authorized hosted deployment are required before real student data or traffic.
