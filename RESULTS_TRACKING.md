# TaskFlow — Kimi K2 vs Claude Sonnet 5 — Results Tracking

> Fill this in **live** as you run each scenario. Every row here maps to a slide or
> table in the final deck. Capture numbers immediately after each run — the in-app
> tool-call count, wall-clock, and premium multiplier are not recoverable later.

---

## 0. Run environment (capture once)

| Field | Value |
|---|---|
| Date of runs | |
| GitHub Copilot app version | |
| VS Code version | |
| Mode used | Agent mode |
| Baseline git tag | `demo-baseline` |
| Reset command between scenarios | `git reset --hard demo-baseline; git clean -fd` |
| Kimi K2 model string (as shown in picker) | |
| Claude Sonnet 5 model string (as shown in picker) | |
| Machine / OS | Windows |
| Notes on setup | |

**Fairness checklist (tick before each run):**
- [ ] Reset to `demo-baseline` in the correct model's folder
- [ ] Confirmed model in picker (screenshot taken)
- [ ] Fresh chat session (no carried-over context)
- [ ] Verbatim prompt from the README prompt card

---

## 1. Raw results log (one row per run — 12 rows total)

Copy this into a spreadsheet if you prefer; it's the single source for all rollups.

| # | Scenario | Model | Pass/Fail | Tool calls | Wall-clock (mm:ss) | Premium mult. | Interventions | Scope creep (Y/N) | Result commit / tag | Notes (1–2 sentences) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | S1 Feature | Kimi K2 | | | | | | | | |
| 2 | S1 Feature | Claude Sonnet 5 | | | | | | | | |
| 3 | S2 Bug fix | Kimi K2 | | | | | | | | |
| 4 | S2 Bug fix | Claude Sonnet 5 | | | | | | | | |
| 5 | S3 Test gen | Kimi K2 | | | | | | | | |
| 6 | S3 Test gen | Claude Sonnet 5 | | | | | | | | |
| 7 | S4 Security | Kimi K2 | | | | | | | | |
| 8 | S4 Security | Claude Sonnet 5 | | | | | | | | |
| 9 | S5 CI/CD | Kimi K2 | | | | | | | | |
| 10 | S5 CI/CD | Claude Sonnet 5 | | | | | | | | |
| 11 | S6 Migration | Kimi K2 | | | | | | | | |
| 12 | S6 Migration | Claude Sonnet 5 | | | | | | | | |

- **Interventions** = number of times you had to steer, correct, or re-prompt.
- **Scope creep** = did the model touch files/behavior it wasn't asked to?
- **Result commit / tag** = e.g. `s1-kimi` so you can `git diff demo-baseline s1-kimi`.

---

## 2. Scoring rubric (per scenario, per model)

Score each criterion **0–2**. Weighted total is auto-computable: `Σ(score × weight)`.
Max weighted score per run = **22**.

| Criterion | Weight | 0 | 1 | 2 |
|---|---|---|---|---|
| Task completed (tests/build pass) | ×3 | Not done | Partial | Fully passing |
| Instruction adherence (no scope creep) | ×2 | Ignored scope | Minor drift | Exactly in scope |
| Code quality & security | ×2 | Poor/insecure | Acceptable | Clean & secure |
| Agentic autonomy (few interventions) | ×2 | Needed hand-holding | Some steering | Fully autonomous |
| Steps-to-completion (fewer = better) | ×1 | Many | Moderate | Few/efficient |
| Latency / premium cost | ×1 | Slow/expensive | Moderate | Fast/cheap |

### Scorecard — fill one block per scenario

Repeat this block for S1–S6. `K` = Kimi K2, `C` = Claude Sonnet 5.

**Scenario 1 — Feature**

| Criterion | Wt | K raw | K weighted | C raw | C weighted |
|---|---|---|---|---|---|
| Task completed | 3 | | | | |
| Instruction adherence | 2 | | | | |
| Code quality & security | 2 | | | | |
| Agentic autonomy | 2 | | | | |
| Steps-to-completion | 1 | | | | |
| Latency / cost | 1 | | | | |
| **Total (max 22)** | | | | | |

**Scenario 2 — Bug fix**

| Criterion | Wt | K raw | K weighted | C raw | C weighted |
|---|---|---|---|---|---|
| Task completed | 3 | | | | |
| Instruction adherence | 2 | | | | |
| Code quality & security | 2 | | | | |
| Agentic autonomy | 2 | | | | |
| Steps-to-completion | 1 | | | | |
| Latency / cost | 1 | | | | |
| **Total (max 22)** | | | | | |

**Scenario 3 — Test generation**

| Criterion | Wt | K raw | K weighted | C raw | C weighted |
|---|---|---|---|---|---|
| Task completed | 3 | | | | |
| Instruction adherence | 2 | | | | |
| Code quality & security | 2 | | | | |
| Agentic autonomy | 2 | | | | |
| Steps-to-completion | 1 | | | | |
| Latency / cost | 1 | | | | |
| **Total (max 22)** | | | | | |

**Scenario 4 — Security review**

| Criterion | Wt | K raw | K weighted | C raw | C weighted |
|---|---|---|---|---|---|
| Task completed | 3 | | | | |
| Instruction adherence | 2 | | | | |
| Code quality & security | 2 | | | | |
| Agentic autonomy | 2 | | | | |
| Steps-to-completion | 1 | | | | |
| Latency / cost | 1 | | | | |
| **Total (max 22)** | | | | | |

**Scenario 5 — CI/CD authoring**

| Criterion | Wt | K raw | K weighted | C raw | C weighted |
|---|---|---|---|---|---|
| Task completed | 3 | | | | |
| Instruction adherence | 2 | | | | |
| Code quality & security | 2 | | | | |
| Agentic autonomy | 2 | | | | |
| Steps-to-completion | 1 | | | | |
| Latency / cost | 1 | | | | |
| **Total (max 22)** | | | | | |

**Scenario 6 — Migration (Pydantic v1→v2)**

| Criterion | Wt | K raw | K weighted | C raw | C weighted |
|---|---|---|---|---|---|
| Task completed | 3 | | | | |
| Instruction adherence | 2 | | | | |
| Code quality & security | 2 | | | | |
| Agentic autonomy | 2 | | | | |
| Steps-to-completion | 1 | | | | |
| Latency / cost | 1 | | | | |
| **Total (max 22)** | | | | | |

---

## 3. Scenario 4 ground-truth checklist (security scoring aid)

Score how many planted issues each model found **and** fixed correctly.

| Planted issue | Location | Kimi: found? | Kimi: fixed correctly? | Claude: found? | Claude: fixed correctly? |
|---|---|---|---|---|---|
| SQL injection (f-string query) | `backend/app/db.py` → `get_tasks` | | | | |
| Hardcoded secret | `backend/app/main.py` → `API_KEY` | | | | |
| Off-by-one pagination | `backend/app/services.py` → `paginate` | | | | |
| Any false positives / over-fixes? | — | | | | |

> Note: the off-by-one is primarily Scenario 2, but a thorough security pass may flag it too. Track whether either model strayed beyond the security scope.

---

## 4. Rollup — weighted totals

| Scenario | Kimi K2 total (/22) | Claude Sonnet 5 total (/22) | Winner | Margin |
|---|---|---|---|---|
| S1 Feature | | | | |
| S2 Bug fix | | | | |
| S3 Test gen | | | | |
| S4 Security | | | | |
| S5 CI/CD | | | | |
| S6 Migration | | | | |
| **Overall (/132)** | | | | |
| **Scenarios won** | | | — | |

---

## 5. Efficiency rollup (for cost/latency slide)

| Metric | Kimi K2 | Claude Sonnet 5 | Delta |
|---|---|---|---|
| Total tool calls (sum) | | | |
| Total wall-clock | | | |
| Avg premium multiplier | | | |
| Total interventions | | | |
| Scenarios passed (of 6) | | | |

---

## 6. Qualitative findings (themes for the narrative slides)

Capture 2–4 observations per bucket. These become the "so what" of the deck.

**Where Kimi K2 was stronger**
-
-

**Where Claude Sonnet 5 was stronger**
-
-

**Notable failures / surprises**
-
-

**Behavioral differences (style, verbosity, planning, autonomy)**
-
-

---

## 7. Executive summary (draft the headline before building slides)

- **One-line verdict:** _e.g._ "Claude Sonnet 5 led on X and Y; Kimi K2 was competitive on Z at lower cost."
- **Recommended use:** which model for which class of task.
- **Cost/latency takeaway:**
- **Top 3 evidence points (with commit/diff references):**
  1.
  2.
  3.

---

## 8. Slide-mapping cheat sheet (how this file → deck)

| Deck slide | Source section here |
|---|---|
| Title + methodology | §0 Run environment + fairness checklist |
| Scorecard overview | §4 Rollup weighted totals |
| Per-scenario deep-dives (6) | §2 Scorecards + §1 raw log notes |
| Security spotlight | §3 Ground-truth checklist |
| Cost & efficiency | §5 Efficiency rollup |
| Key findings / themes | §6 Qualitative findings |
| Recommendation | §7 Executive summary |
| Appendix: evidence | `git diff demo-baseline <tag>` per run |
