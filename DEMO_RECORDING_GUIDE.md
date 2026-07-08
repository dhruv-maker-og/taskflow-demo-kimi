# Demo Recording Guide — Kimi K2 vs Claude Sonnet 5

A step-by-step checklist to record a clean, credible, side-by-side model
comparison across the 6 TaskFlow scenarios, using the
[**GitHub Copilot desktop app**](https://github.com/features/ai/github-app).
Follow it top to bottom.

---

## 0. Golden rules

1. **Identical starting state** — start every session from `demo-baseline` in a **new
   working tree** (or **cloud sandbox**). Isolation *is* your reset; no run touches
   another. (Only local-repository sessions need `git reset --hard demo-baseline`.)
2. **Identical prompt** — copy-paste from `README.md`; never retype (retyping = drift).
3. **One variable at a time** — keep session **mode** and **reasoning effort** the same;
   only the **model** changes between paired runs.
4. **Show the setup on camera** — the repo, the run location, the mode, and the model
   picker — so viewers trust the fairness.
5. **Don't gamble the whole demo live** — pre-run the slow scenarios (see §6).

---

## 1. One-time preparation (day before)

- [ ] Complete **First-time setup** in `README.md` (backend venv, `npm install`, git baseline).
- [ ] Install and sign in to the **GitHub Copilot desktop app**; connect this repo
      (local folder, or a pushed GitHub repo so you can start sessions from issues).
- [ ] Confirm the app runs: backend on :8000, frontend on :5173, board loads.
- [ ] Confirm `pytest` shows **2 failing tests** on the baseline (expected).
- [ ] In the app's **model picker**, confirm **both** models are available:
      *Kimi K2* and *Claude Sonnet 5*. Note each model's usage/credit cost.
- [ ] Decide the **session mode** (e.g., Autopilot) and **reasoning effort** you'll use
      for every run, and stick to it.
- [ ] Do one full dry run of Scenario 1 with each model. Time them. This calibrates
      your narration pace and surfaces environment issues early.
- [ ] Open the scoring sheet (rubric in `README.md`) ready to fill in.

---

## 2. Environment prep (every recording session)

- [ ] Close noisy apps (Teams, Outlook, notifications). Enable **Do Not Disturb**.
- [ ] Set display to **1920×1080**; bump the Copilot app + terminal font so text is
      readable on playback.
- [ ] Light color theme (better for video compression and readability).
- [ ] Hide secrets: no real tokens in env, terminals, or `.env`. This repo's only
      "secret" is the fake planted one.
- [ ] Terminal font size up; clear scrollback (`Clear-Host`).
- [ ] Pre-open the two run terminals (backend + frontend) and the browser tab.
- [ ] Have `README.md` open in a side tab to copy prompts from.

---

## 3. Recording setup

Pick your tool (OBS Studio recommended; Xbox Game Bar / Camtasia fine).

- [ ] **Resolution/FPS:** 1080p, 30fps is plenty for screen capture.
- [ ] **Audio:** test mic levels; record narration live or add voiceover later.
- [ ] **Cursor highlight:** enable a cursor emphasis/click highlight so viewers
      follow the action.
- [ ] **Scenes to prepare in OBS:**
  - *Scene A — Copilot app* (session prompt box, model/mode pickers, and the
    session's file/diff view visible).
  - *Scene B — Browser* (the TaskFlow board) for visual scenarios (1, 2, 4).
  - *Scene C — Split* (Copilot app left, browser right) for feature scenarios.
- [ ] Do a 20-second test recording and play it back: check text legibility + audio.

---

## 4. Recording layout options (choose one)

**Option A — Sequential, edited into split-screen (recommended).**
Record Kimi's full session, then Claude's full session of the *same* scenario
separately. In editing, place them side by side and sync the start. Cleanest and
lowest risk. (Each session already runs in its own isolated worktree, so this is
trivially fair.)

**Option B — True live split-screen.**
Run both model sessions in parallel in the app (they're isolated by design) and tile
the two session views. Higher cognitive load and narration complexity; only do this
if comfortable.

> For a first recording, use **Option A**.

---

## 5. The per-scenario recording loop

Repeat this for each scenario (1–6), once per model.

1. [ ] **New session:** click **+** next to **Sessions**, pick this repo, and choose
       **new working tree** from `demo-baseline` (on camera). This is the fair reset.
2. [ ] **State the setup** (1 sentence): "Same repo, same prompt, same mode/effort,
       model = Kimi K2, Scenario 3: test generation."
3. [ ] **Select the model + reasoning effort** in the session pickers (show on screen),
       and confirm the **session mode** matches the other model's run.
4. [ ] **Paste the exact prompt** from `README.md` into the prompt box. Do not edit it.
5. [ ] **Let it run.** Narrate what the agent is doing (planning, editing files,
       running tests). Don't interrupt unless it stalls.
6. [ ] **Show the result:**
   - Scenarios 1, 2, 4 → launch the app from the session's worktree and switch to the
     **browser** and/or terminal to show the board updating / tests going green.
   - Scenarios 3, 5, 6 → show the **terminal** (pytest/coverage, build, app startup)
     or the session's **diff view**.
7. [ ] **Independently verify** — you run `pytest` / reload the board yourself, and
       optionally **review + merge** the session's PR in the app.
8. [ ] **Fill the scorecard** immediately (completed?, # tool calls, time,
       interventions, usage/credits, notes).
9. [ ] **Start a fresh session** and repeat for the other model.

> For the two headline scenarios (1 and 2), record **2–3 sessions per model** so you
> can show consistency/variance and pick the clearest take.

---

## 6. Live vs pre-recorded split

To keep the final video tight and safe:

- **Record truly live:** Scenario 1 (feature) and Scenario 4 (security) — the most
  visual and differentiating.
- **Pre-record beforehand:** Scenarios 3, 5, 6 (longer, more terminal-heavy) and drop
  the results into a summary/heatmap slide. Because sessions are isolated, you can even
  queue several in parallel in the app ahead of time.
- **Optional live:** Scenario 2 (fast, satisfying red→green).

Showing **one failure or partial result is good** — it builds credibility. Don't hide it.

---

## 7. Narration script skeleton (per scenario)

> "Here's the baseline TaskFlow board. I've started a fresh session from
> `demo-baseline` in its own worktree. I'm selecting **[model]** with **[effort]** in
> **[mode]** mode, and giving it this exact prompt — the same one I'll give the other
> model. Watch what it does… [it's planning / editing services.py / running the tests].
> Now let's verify — I'll reload the board / run pytest myself.
> Result: [passed / failed], [N] tool calls, about [time]. Scoring it [x/…]."

Keep it factual. Let the models' behavior speak.

---

## 8. Post-production

- [ ] Trim dead air (installs, long thinking) — jump-cut or 2x speed with a "⏩" label.
- [ ] Add a **title card per scenario** (name + which models).
- [ ] Side-by-side sync (Option A): align both sessions to the moment the prompt is sent.
- [ ] Add a **results overlay** at the end of each scenario (the scorecard row).
- [ ] Final **summary slide/heatmap**: 6 scenarios × 2 models, plus the cost story
      (e.g., "Kimi ~X% of the quality at 1/N the usage cost").
- [ ] Re-watch once for any secret/PII leakage before publishing.

---

## 9. Pre-flight checklist (tape this to your monitor)

- [ ] DND on, notifications off
- [ ] Baseline verified (`pytest` = 2 failing, board loads)
- [ ] Both terminals + browser open
- [ ] `README.md` prompts open to copy
- [ ] Scorecard open
- [ ] Recording tool armed, mic tested, cursor highlight on
- [ ] New session from `demo-baseline` (new working tree)
- [ ] Correct model, reasoning effort, and session mode selected

---

## 10. Fast reset reference

```powershell
# Preferred: no manual reset needed — start each session in the Copilot app from
# demo-baseline in a NEW WORKING TREE (or cloud sandbox). Every session is isolated.

# Only if a session ran against your LOCAL repository, reset it between runs:
git reset --hard demo-baseline
git clean -fd

# Restart backend if a scenario changed it (from the session's worktree):
#   Ctrl+C in the backend terminal, then:
uvicorn app.main:app --reload --port 8000
```
