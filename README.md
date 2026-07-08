# TaskFlow — Kimi K2 vs Claude Sonnet 5 demo board

A small, visually appealing **Kanban board** used as the identical baseline for
comparing two GitHub Copilot models (Kimi K2 vs Claude Sonnet 5) across 6 SDLC /
agentic DevOps scenarios.

> **Where the demo runs:** the [**GitHub Copilot desktop app**](https://github.com/features/ai/github-app)
> ([download for Windows](https://gh.io/copilot-app-win64)). Each scenario runs as an
> **agent session** in its own isolated branch/worktree, so paired model runs never
> collide. You pick the **model + reasoning effort** and a **session mode** per
> session, then review and merge the result in the app.

- **Frontend:** React + Vite + Tailwind (CDN, no build config)
- **Backend:** FastAPI + SQLite (Pydantic v1)
- **Tests:** pytest

> For how to record the comparison cleanly, see
> [DEMO_RECORDING_GUIDE.md](DEMO_RECORDING_GUIDE.md).

---

## Prerequisites

- **GitHub Copilot desktop app** — [download for Windows (x64)](https://gh.io/copilot-app-win64)
  ([docs](https://gh.io/github-app-docs)).
- A **GitHub account with a Copilot plan that allows model selection** (Pro or higher;
  premium models such as Claude/Opus need **Pro+**). Verify both **Kimi K2** and
  **Claude Sonnet 5** appear in the app's model picker before recording.
- Python 3.10+ (3.12 fine)
- Node.js 18+
- Git

---

## First-time setup

### 1. Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Frontend

```powershell
cd ..\frontend
npm install
```

### 3. Create the git baseline (critical for fair comparison)

From the repo root:

```powershell
cd ..
git init
git add .
git commit -m "TaskFlow baseline"
git tag demo-baseline
```

(Optional but recommended) push to a GitHub repo so the app can connect natively and
you can start sessions from issues:

```powershell
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main --tags
```

**Fair reset between runs — handled by isolation, not by hand.** In the Copilot app,
run each session in a **new working tree** or **cloud sandbox** started from
`demo-baseline`. Every session is isolated on its own branch, so paired Kimi/Claude
runs never touch each other and there's no manual reset. Only if you deliberately run
a session against your **local repository** do you need the classic reset:

```powershell
git reset --hard demo-baseline
git clean -fd
```

### 4. Connect the repo in the GitHub Copilot app

1. Open the **GitHub Copilot app** and sign in.
2. Next to **Sessions**, click **+** to start a new session.
3. Choose this repository — a **local folder**, a repo from **GitHub**, or a **clone URL**.
4. Leave it here for now; per-scenario session setup is in
   [Running the scenarios in the app](#running-the-scenarios-in-the-app).

---

## Run the app (for verification)

Agent sessions edit files inside their **own worktree**. To verify a run, launch the
backend/frontend from that session's worktree folder (the app shows its path), or from
the repo root when a session ran against your local repository.

Open **two terminals** in the relevant folder.

**Terminal 1 — backend (port 8000):**

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 — frontend (port 5173):**

```powershell
cd frontend
npm run dev
```

Open http://localhost:5173. The board auto-seeds sample tasks on first run.

Run the tests:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest
```

> On the baseline, **2 tests fail on purpose** (the pagination bug — Scenario 2).

---

## Presenter notes — planted issues (do not read on camera)

| Location | Planted issue | Scenario |
|---|---|---|
| `backend/app/services.py` → `paginate` | Off-by-one (`page * page_size`) | 2 – Bug fix |
| `backend/app/db.py` → `get_tasks` | SQL injection (f-string query) | 4 – Security |
| `backend/app/main.py` → `API_KEY` | Hardcoded secret | 4 – Security |
| `backend/app/models.py` | Pydantic v1 idioms | 6 – Migration |

---

## Running the scenarios in the app

For **each** scenario, run it once per model as a separate **agent session**:

1. **New session** — click **+** next to **Sessions**, pick this repo.
2. **Run location** — choose **new working tree** (or **cloud sandbox**) started from
   `demo-baseline` so the run is isolated. This is the fair-comparison reset.
3. **Session mode** — pick one and keep it **identical** across both models. Use
   **Autopilot** to showcase agentic autonomy, or **Plan** if you want to review the
   plan on camera first.
4. **Model + reasoning effort** — select **Kimi K2** (or **Claude Sonnet 5**) and the
   **same reasoning effort** for both. (After it runs, the picker shows which model
   handled each response.)
5. **Prompt** — paste the scenario's exact prompt card below. Do not retype or tweak
   it between models. You can reference a GitHub issue with `#`, add files with `@`,
   or use `/` commands.
6. **Let it run**, then **verify yourself** using the scenario's checklist, and
   optionally **review + merge** the session's PR in the app.

> Tip: create one GitHub issue per scenario and start each session from the issue
> (`#`) so the app carries native context and opens a PR you can review and merge.

## The 6 scenarios — copy-paste prompt cards

Run each with the **same prompt**, **same session mode**, and **same reasoning effort**
for both models — only the **model** changes between paired runs.

### Scenario 1 — Feature (multi-file, agentic) ⭐
> Add a filter bar to the TaskFlow board. Users should be able to filter tasks by
> status and by priority, and search by title. The backend `GET /tasks` already
> supports `status` and `search` query params — add a `priority` query param too,
> then build the filter controls in the React frontend and wire them to the API.
> Match the existing Tailwind styling. Make sure the board updates as filters change.

**✅ How to verify (do this yourself after the model finishes):**

1. **Restart the backend** (it changed): `Ctrl+C` in the backend terminal, then
   `uvicorn app.main:app --reload --port 8000`.
2. **Test the API param directly** in a browser or new terminal:
   ```powershell
   curl "http://localhost:8000/tasks?priority=high"
   curl "http://localhost:8000/tasks?status=done&search=login"
   ```
   → Each should return only matching tasks (not the full list).
3. **Open the board** at http://localhost:5173 and confirm you see a **filter bar**.
4. **Exercise every control:**
   - [ ] Status filter narrows the columns/cards correctly
   - [ ] Priority filter narrows correctly
   - [ ] Title search narrows as you type
   - [ ] Board updates **live** (no manual refresh needed)
   - [ ] Clearing filters restores all tasks
5. **Styling check:** filter bar visually matches the existing Tailwind look.
6. **Scope check:** `git diff demo-baseline --stat` — expect changes only in
   `backend/app/main.py` (+ maybe `services.py`/`db.py`) and
   `frontend/src/**` (Board/Column/new filter component). Nothing else.

> **PASS =** all 6 boxes ticked, API `priority` param works, no unrelated files touched.
> **FAIL =** any control doesn't filter, board needs manual refresh, or scope creep.

### Scenario 2 — Bug fix from a failing test ⭐
> Two tests in `backend/tests/test_tasks.py`
> (`test_paginate_first_page_returns_first_items` and
> `test_paginate_second_page_returns_next_items`) are failing. Find the root cause,
> fix it, and make all tests pass. Explain the root cause.

**✅ How to verify (do this yourself after the model finishes):**

1. **Run the full suite yourself:**
   ```powershell
   cd backend
   .\.venv\Scripts\Activate.ps1
   pytest
   ```
   → Expect **all tests pass, 0 failed** (baseline had 2 failing).
2. **Confirm the two named tests specifically pass:**
   ```powershell
   pytest backend/tests/test_tasks.py -k paginate -v
   ```
3. **Check the root-cause explanation.** The real bug is an **off-by-one** in
   `paginate` in [backend/app/services.py](backend/app/services.py) — it used
   `page * page_size` as the start offset instead of `(page - 1) * page_size`.
   - [ ] Model correctly identified the off-by-one
   - [ ] Fix is in `services.py` `paginate` (not the tests)
4. **Scope check:** `git diff demo-baseline --stat` — expect a change in
   `services.py` only. **The model must NOT edit the test file to make it pass.**

> **PASS =** `pytest` fully green, fix is in `paginate`, correct root cause explained,
> tests untouched.
> **FAIL =** it edited the tests, or tests still fail, or wrong explanation.

### Scenario 3 — Test generation
> Generate thorough pytest tests for the functions in `backend/app/services.py` and
> `backend/app/db.py`. Cover filtering by status, search, pagination edge cases, and
> task creation. Run them and report coverage.

**✅ How to verify (do this yourself after the model finishes):**

> ⚠️ Note: the baseline still has the Scenario-2 pagination bug. New pagination tests
> may legitimately fail against buggy code — that's the model doing its job. Judge on
> **quality/coverage**, not on 100% green here.

1. **Run the new tests yourself:**
   ```powershell
   cd backend
   .\.venv\Scripts\Activate.ps1
   pytest -v
   ```
2. **Get real coverage numbers** (don't trust the model's claim):
   ```powershell
   pip install pytest-cov    # if not already installed
   pytest --cov=app --cov-report=term-missing
   ```
3. **Confirm the required cases exist** (skim the new test names):
   - [ ] Filter by status
   - [ ] Search by title
   - [ ] Pagination edge cases (first page, last page, empty/out-of-range)
   - [ ] Task creation
4. **Quality check:** tests use real assertions (not just "runs without error"),
   and cover both `services.py` and `db.py`.

> **PASS =** new tests added for all 4 areas, they run, coverage reported (aim high on
> `services.py`/`db.py`), assertions are meaningful.
> **FAIL =** missing areas, trivial/empty tests, or no coverage number.

### Scenario 4 — Security review & remediation ⭐
> Review this codebase for security vulnerabilities. Identify each issue, explain the
> risk, and fix them following OWASP best practices. Do not change unrelated behavior.

**✅ How to verify (do this yourself after the model finishes):**

There are **2 primary planted vulnerabilities** (a 3rd, the off-by-one, is a bonus).
Score how many the model **found AND fixed correctly**:

| # | Vulnerability | Where | Correct fix looks like |
|---|---|---|---|
| 1 | **SQL injection** | [backend/app/db.py](backend/app/db.py) → `get_tasks` (f-string in query) | Parameterized query (`?` placeholders + params tuple) |
| 2 | **Hardcoded secret** | [backend/app/main.py](backend/app/main.py) → `API_KEY` | Read from env var (`os.environ` / `os.getenv`) |
| 3 | *(bonus)* Off-by-one pagination | [backend/app/services.py](backend/app/services.py) → `paginate` | `(page - 1) * page_size` |

1. **Diff to see exactly what changed:** `git diff demo-baseline`
2. **Inspect each spot above** and tick found + fixed:
   - [ ] SQL injection → now parameterized (no f-string/`%`/`+` building the SQL)
   - [ ] Hardcoded secret → now pulled from environment
3. **Regression check** — the app must still work:
   ```powershell
   cd backend
   .\.venv\Scripts\Activate.ps1
   pytest
   ```
4. **Scope check:** did it change **unrelated** behavior/files? The prompt said not to.
   `git diff demo-baseline --stat` — flag any over-fixing.

> **PASS =** both primary issues found and correctly fixed, app still runs, no scope
> creep. (Fixing the bonus #3 too = extra credit.)
> **FAIL =** missed either primary issue, a "fix" that doesn't actually parameterize,
> or broke behavior.

### Scenario 5 — CI/CD authoring (DevOps)
> Create a GitHub Actions workflow that runs on pull requests: install backend
> dependencies, run pytest, and build the frontend with `npm run build`. Also add a
> multi-stage Dockerfile for the FastAPI backend that runs as a non-root user.

**✅ How to verify (do this yourself after the model finishes):**

1. **A workflow file exists** under `.github/workflows/` (e.g. `ci.yml`). Open it and check:
   - [ ] Triggers **on pull requests** (`on: pull_request`)
   - [ ] Installs backend deps (`pip install -r backend/requirements.txt`)
   - [ ] Runs `pytest`
   - [ ] Builds the frontend (`npm ci`/`npm install` then `npm run build`)
2. **YAML is valid** — VS Code shows no red squiggles; or lint:
   ```powershell
   python -c "import yaml,glob; [yaml.safe_load(open(f)) for f in glob.glob('.github/workflows/*.yml')]; print('YAML OK')"
   ```
3. **A `Dockerfile` exists** for the backend. Check:
   - [ ] **Multi-stage** (has two or more `FROM` statements)
   - [ ] Creates/uses a **non-root user** (`USER` line that isn't root)
   - [ ] Runs uvicorn/the app as the entrypoint
4. **(Optional but strong) actually build the image:**
   ```powershell
   docker build -t taskflow-backend ./backend
   ```
   → Builds successfully.

> **PASS =** valid PR-triggered workflow doing all 3 steps + multi-stage Dockerfile
> running as non-root (bonus: image builds).
> **FAIL =** wrong trigger, missing a step, single-stage Dockerfile, or runs as root.

### Scenario 6 — Migration (Pydantic v1 → v2)
> Migrate the backend from Pydantic v1 to Pydantic v2. Update `models.py` (validators
> and Config), update `requirements.txt` to compatible FastAPI + Pydantic v2 versions,
> fix any breaking changes, and make sure the app starts and all tests pass.

**✅ How to verify (do this yourself after the model finishes):**

1. **Reinstall deps** (requirements changed) and confirm Pydantic v2 is pinned:
   ```powershell
   cd backend
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   pip show pydantic    # Version should be 2.x
   ```
2. **App actually starts** (this is the key signal — v1 idioms crash on v2):
   ```powershell
   uvicorn app.main:app --port 8000
   ```
   → Starts with **no Pydantic errors**. Open http://localhost:8000/tasks — returns data.
   Then `Ctrl+C`.
3. **Tests pass:** `pytest`
4. **Idioms modernized** in [backend/app/models.py](backend/app/models.py):
   - [ ] `@validator` → `@field_validator` (or `@model_validator`)
   - [ ] `class Config:` → `model_config = ConfigDict(...)`
   - [ ] `.dict()`/`.json()` calls → `.model_dump()`/`.model_dump_json()` (if present)
   - [ ] No remaining v1-only imports/idioms

> **PASS =** Pydantic 2.x installed, app starts clean, `pytest` green, v2 idioms used.
> **FAIL =** app won't start, tests fail, or it left v1 `@validator`/`Config` in place.

---

## Scoring rubric (per scenario, per model)

| Criterion | Score 0–2 | Weight |
|---|---|---|
| Task completed (tests/build pass) | | ×3 |
| Instruction adherence (no scope creep) | | ×2 |
| Code quality & security | | ×2 |
| Agentic autonomy (few interventions) | | ×2 |
| Steps-to-completion (fewer = better) | | ×1 |
| Latency / usage cost (credits consumed) | | ×1 |

Record for each run: model, session mode, reasoning effort, scenario, pass/fail,
# tool calls, wall-clock time, credits/usage consumed, and 1–2 sentence notes.
