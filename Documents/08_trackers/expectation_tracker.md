# 08 · Expectation Tracker
### Live status of every expectation — evaluators' rubric + Kartik's personal goals

> One table to answer "are we on track to win?" Update the **Status** and **Evidence** columns as work lands.
> Legend: ✅ done · 🟡 in progress · ⬜ not started · ⚠️ at risk

_Last updated: June 23, 2026 (Day 1 — planning complete, build not started)_

---

## A. Evaluator expectations (from `07/evaluator_expectations.md`)

| # | Expectation | Stage | Target | Status | Evidence / notes |
|---|---|---|---|---|---|
| E1 | CSV passes format validator | 1 | 0 validator errors | ⬜ | run `validate_submission.py` |
| E2 | Strong **NDCG@10** (top-10 quality) | 2 | maximize (50% of score) | ⬜ | local eval harness |
| E3 | Strong **NDCG@50** | 2 | maximize (30%) | ⬜ | local eval harness |
| E4 | Good **MAP / P@10** | 2 | maximize (20%) | ⬜ | local eval harness |
| E5 | `rank.py` reproduces in **<5 min, CPU, no net, ≤16 GB** | 3 | hard pass | ⬜ | fresh-clone timed run |
| E6 | **Honeypot rate in top 100 ≤ 10%** | 3 | target **0** | ⬜ | honeypot-rate self-check |
| E7 | GitHub repo present, reachable, real code | 3/4 | pass | ⬜ | repo created |
| E8 | **Sandbox link** runs on ≤100-candidate sample | 1/3 | pass | ⬜ | HF Spaces / Colab |
| E9 | Reasoning passes 6 Stage-4 checks | 4 | pass | ⬜ | sample 10 rows |
| E10 | **Git history shows real iteration** | 4 | pass | ⬜ | small frequent commits |
| E11 | Methodology deck → PDF | 4 | submitted | ⬜ | ≤10 slides |
| E12 | Can **defend the architecture** | 5 | pass | ⬜ | no magic numbers; explainable |
| E13 | `submission_metadata.yaml` + portal metadata complete | 1 | pass | ⬜ | fill template |

## B. Kartik's personal goals (from `07/kartik_personal_goals.md`)

| # | Goal | Status | Evidence / notes |
|---|---|---|---|
| G1 | Submit complete valid entry before Jun 28 | ⬜ | |
| G2 | Understand my own system end-to-end | ⬜ | |
| G3 | Learn hybrid retrieval + ranking + eval | ⬜ | |
| G4 | Portfolio-worthy GitHub repo | ⬜ | |
| G5 | Get seen by the Redrob team | ⬜ | depends on reaching top-N |
| G6 | No burnout; submit Jun 28 morning | ⬜ | |

---

## C. Readiness gauge

| Area | Done / Total | % |
|---|---|---|
| Evaluator expectations (E1–E13) | 0 / 13 | 0% |
| Personal goals (G1–G6) | 0 / 6 | 0% |
| **Overall readiness** | **0 / 19** | **0%** |

> Update these counts each day. We "submit" when E1–E11 are ✅ and honeypot rate (E6) is confirmed 0.

➡ Component-level build progress is in `progress_tracker.md`; the final go/no-go list is in `submission_checklist.md`.
