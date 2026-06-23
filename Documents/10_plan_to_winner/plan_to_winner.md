# 10 · Plan to Winner ⭐
### The master tracker — the single "are we on track to win?" page

> Open this every morning. It rolls up the whole effort: the win condition, the 5 scored axes, the milestone path, and links into every sub-tracker. When this page is all green, we submit.
>
> _Last updated: June 23, 2026 (Day 0 — planning complete, build not started)_

---

## 1. The win condition (what "won" means)

> Top-10 a real recruiter would nod at · **≥2 hero candidates** keyword filters bury · **honeypot rate in top-100 = 0** · every pick has a grounded reason · baseline lift quantified · `rank.py` runs from a fresh clone in **<5 min CPU/offline** · deck tells one story in ≤10 slides.

## 2. The 5 things we're scored on → our status

| # | Scored surface | Weight / gate | Status |
|---|---|---|---|
| 1 | **NDCG@10 / @50** (top ordering) | 80% of composite | ⬜ not started |
| 2 | **MAP / P@10** | 20% of composite | ⬜ |
| 3 | **Reproduces in limits** (Stage 3) | hard gate | ⬜ |
| 4 | **Reasoning quality + git authenticity** (Stage 4) | gate | ⬜ |
| 5 | **Defend-your-work** (Stage 5) | gate | ⬜ |

## 3. The path to win — milestone gates

| Gate | By | Definition of "passed" | Status |
|---|---|---|---|
| **G1 · Skeleton** | Day 1 | first **valid** `submission.csv` (validator green) | ⬜ |
| **G2 · Real ranker** | Day 2 | hybrid retrieval + multi-signal scoring; top-100 defensible | ⬜ |
| **G3 · Measured** | Day 3 | local NDCG/MAP harness + honeypot rate = 0 | ⬜ |
| **G4 · Explained** | Day 4 | grounded non-LLM reasoning + 2–3 hero examples + lift chart | ⬜ |
| **G5 · Real & shipped** | Day 5 | fresh-clone <5 min · README · sandbox · deck→PDF | ⬜ |
| **G6 · Submitted** | Jun 28 | validator green · honeypot 0 · metadata complete · uploaded | ⬜ |

## 4. Overall readiness

| Roll-up | Done / Total | % |
|---|---|---|
| Milestone gates (G1–G6) | 0 / 6 | 0% |
| Scored surfaces ready (1–5) | 0 / 5 | 0% |
| DQ guards green (see `11`) | 0 / 8 | 0% |
| Build layers done (see `12`) | 0 / 6 | 0% |
| **OVERALL** | **0 / 25** | **0%** |

## 5. The war-room (sub-trackers this rolls up)

| Tracker | Question it answers |
|---|---|
| `08_trackers/expectation_tracker` | Are we meeting every evaluator + personal expectation? |
| `11_disqualification_watch` | Are we safe from every way to get DQ'd? |
| `12_layer_tracker` | Is each architecture layer built? |
| `13_github_commit_tracker` | Is our git history authentic (Stage-4)? |

## 6. The "we've won" checklist (run at the very end)

- ☐ Composite-driving metrics (NDCG@10/@50) maximized on local eval
- ☐ Honeypot rate in top-100 = **0**
- ☐ ≥2 hero candidates documented with evidence
- ☐ Reproduces from fresh clone in <5 min CPU/offline (timed)
- ☐ Reasoning passes all 6 Stage-4 checks
- ☐ Git history shows real iteration
- ☐ Sandbox link live · deck → PDF · metadata honest
- ☐ Submitted Jun 28 **morning**, then frozen

> 🟢 = on track · 🟡 = at risk · 🔴 = blocked. Today: **all ⬜ (Day 0)** — build starts next.
