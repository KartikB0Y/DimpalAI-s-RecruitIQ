# 11 · Disqualification Watch 🚨
### Every way to get DQ'd — with the guard we built and a live status

> Disqualification ignores how good your ranking is. One format slip or one honeypot cluster and the whole submission is void. This board tracks every elimination path in the spec and our defense against it.
> Legend: 🟢 guarded & verified · 🟡 guard built, not verified · 🔴 unguarded / at risk · ⬜ not addressed yet
>
> _Last updated: June 23, 2026 (Day 0)_

---

## A. Stage 1 — Format auto-reject

| # | DQ trigger | Our guard | Status |
|---|---|---|---|
| 1 | Not exactly 100 data rows (99/101) | writer asserts 100; `validate_submission.py` in CI | ⬜ |
| 2 | Ranks not 1–100 each once / start at 0 | writer generates ranks 1..100; validator check | ⬜ |
| 3 | Duplicate or non-existent `candidate_id` | dedupe + membership check vs candidates.jsonl | ⬜ |
| 4 | Score not non-increasing by rank | sort by score desc, tie-break candidate_id asc | ⬜ |
| 5 | Wrong header / not UTF-8 / not `.csv` | fixed header constant; UTF-8 write | ⬜ |
| 6 | All scores identical (model not differentiating) | continuous FitScore; assert variance > 0 | ⬜ |
| 7 | Missing **sandbox link** | HF Space / Colab created + linked in metadata | ⬜ |

## B. Stage 3 — Code reproduction + honeypot

| # | DQ trigger | Our guard | Status |
|---|---|---|---|
| 8 | **Honeypot rate >10% in top-100** | consistency filter forces honeypots to ~0; **pre-submit self-check must read 0** | ⬜ |
| 9 | Can't reproduce in 5 min / 16 GB / CPU / no-net | offline pre-compute; `rank.py` = pure NumPy; **timed fresh-clone run** + Dockerfile | ⬜ |
| 10 | Missing / fabricated code repo | real GitHub repo, committed artifacts + build script | ⬜ |
| 11 | Non-deterministic (CSV won't reproduce) | fixed seeds everywhere → byte-for-byte repro | ⬜ |

## C. Stage 4 — Manual review

| # | DQ trigger | Our guard | Status |
|---|---|---|---|
| 12 | Failed reasoning checks (hallucination, templated, rank-mismatch) | non-LLM **extractive** reasoning, faithful by construction (see `04_design`) | ⬜ |
| 13 | **Flat git history** / single dump | commit small & often from Day 1 (see `13`) | ⬜ |
| 14 | Codebase is "entirely LLM API calls" | rank pipeline has **zero** LLM calls; real engineering | ⬜ |

## D. Stage 5 — Defend-your-work

| # | DQ trigger | Our guard | Status |
|---|---|---|---|
| 15 | Can't explain architecture / contradicts code | no magic numbers (all in config); Kartik owns every decision (see `12_layer_tracker`) | ⬜ |

## E. Process

| # | DQ-adjacent risk | Our guard | Status |
|---|---|---|---|
| 16 | Burned all 3 submissions experimenting | validate locally; no live leaderboard → submit deliberately | ⬜ |
| 17 | Submitted at 11:59 PM, upload failed | submit **Jun 28 morning** with buffer | ⬜ |

---

## Risk summary

| Stage | Triggers | 🟢 | 🟡 | 🔴/⬜ |
|---|---|---|---|---|
| 1 Format | 7 | 0 | 0 | 7 |
| 3 Repro/honeypot | 4 | 0 | 0 | 4 |
| 4 Review | 3 | 0 | 0 | 3 |
| 5 Interview | 1 | 0 | 0 | 1 |
| Process | 2 | 0 | 0 | 2 |

> **The two that end the game instantly:** #8 (honeypot >10%) and #9 (can't reproduce). Guard these from Day 1 and re-verify before every submission.
