# TaskFlow — Copilot instructions

TaskFlow is a fixed **Kanban board baseline** used to compare Copilot models (Kimi K2 vs
Claude Sonnet 5) across 6 SDLC scenarios. Each scenario runs as an isolated agent session
from git tag `demo-baseline`.

## Intentional planted bugs — do NOT fix unless a scenario explicitly targets them

These are deliberate demo targets. The baseline also ships **2 failing pytest tests on
purpose**. Leave all of them as-is unless the active task calls for the fix:

- `backend/app/services.py` `paginate` — off-by-one (`page * page_size`). Scenario 2.
- `backend/app/db.py` `get_tasks` — SQL injection via f-string. Scenario 4.
- `backend/app/main.py` `API_KEY` — hardcoded secret. Scenario 4.
- `backend/app/models.py` — Pydantic v1 idioms (`@validator`, `class Config: orm_mode`). Scenario 6.

## Stack

- **Backend:** FastAPI + SQLite, **Pydantic v1** (stay on v1 unless migrating). pytest.
- **Frontend:** React 18 + Vite, **Tailwind via CDN** (no build config — see `frontend/index.html`).

## Conventions

- Keep every change **scoped to the task** — no drive-by refactors, added error handling,
  or comments. Scope is verified via `git diff demo-baseline --stat`.
- Preserve the existing Tailwind styling when editing the frontend.
- `GET /tasks` supports `status`, `search`, `page`, `page_size` query params.

## Commands (Windows PowerShell)

- Backend: `cd backend; .\.venv\Scripts\Activate.ps1; uvicorn app.main:app --reload --port 8000`
- Tests: `cd backend; .\.venv\Scripts\Activate.ps1; pytest`
- Frontend: `cd frontend; npm run dev` (port 5173)
