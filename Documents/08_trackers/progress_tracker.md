# 08 · Progress Tracker
### Component build status across the 5 days

> Legend: ✅ done · 🟡 in progress · ⬜ not started · ⚠️ blocked
> _Last updated: June 23, 2026 — planning docs complete; code not started._

---

## Build components

| # | Component | Folder/module | Priority | Day | Status |
|---|---|---|---|---|---|
| 1 | Repo scaffold + deps (uv, pyproject) | repo root | P0 | 1 | ⬜ |
| 2 | Ingest + normalize 100k (`ingest.py`) | src | P0 | 1 | ⬜ |
| 3 | Feature engineering (`features.py`) | src | P0 | 1 | ⬜ |
| 4 | **Honeypot / consistency flags** | features | P0 | 1 | ⬜ |
| 5 | Naive scorer → first valid CSV | src/scripts | P0 | 1 | ⬜ |
| 6 | Profile passages (`represent.py`) | src | P0 | 2 | ⬜ |
| 7 | Offline local embeddings (`embed.py`) | src | P0 | 2 | ⬜ |
| 8 | BM25 sparse index | retrieve | P0 | 2 | ⬜ |
| 9 | Hybrid retrieval + RRF (`retrieve.py`) | src | P0 | 2 | ⬜ |
| 10 | Multi-signal scoring (`score.py`) | src | P0 | 2 | ⬜ |
| 11 | Behavioral multiplier + penalties | score | P0 | 2 | ⬜ |
| 12 | Local eval harness (NDCG/MAP/P@k) | eval | P0 | 3 | ⬜ |
| 13 | Synthetic fits/non-fits + LLM-judge (offline) | eval | P1 | 3 | ⬜ |
| 14 | Weight tuning + ablations | eval/config | P1 | 3 | ⬜ |
| 15 | Honeypot-rate self-check | eval | P0 | 3 | ⬜ |
| 16 | Deterministic reasoning (`reason.py`) | src | P1 | 4 | ⬜ |
| 17 | Hero examples + baseline lift chart | eval/deck | P1 | 4 | ⬜ |
| 18 | Fresh-clone timed run (<5 min) | repo | P0 | 5 | ⬜ |
| 19 | README + metadata.yaml | repo | P1 | 5 | ⬜ |
| 20 | Sandbox link (HF/Colab) | sandbox | P1 | 5 | ⬜ |
| 21 | Methodology deck → PDF | deck | P1 | 5 | ⬜ |
| 22 | Final validate + submit | — | P0 | Jun 28 | ⬜ |

---

## Daily log

| Day | Date | What got done | Blockers |
|---|---|---|---|
| 0 | Jun 23 | Studied dataset; reorganized docs into `Documents/`; locked strategy & plan | — |
| 1 | Jun 24 | _(to fill)_ | |
| 2 | Jun 25 | | |
| 3 | Jun 26 | | |
| 4 | Jun 27 | | |
| 5 | Jun 28 | | |

> Note: dates in this log follow the build timeline in `05_plan` (Day 1 work happens Jun 23–24; adjust as we go).

---

## Decision log (for the Stage-5 interview)

| Date | Decision | Why |
|---|---|---|
| Jun 23 | No live LLM at rank time | Rules (no net, 5 min) + JD says it won't scale |
| Jun 23 | Local embeddings + flat-file artifacts (no Postgres/pgvector) | Reproducible, fits CPU/offline budget |
| Jun 23 | Behavioral signals as a **multiplier**, not additive | Matches `redrob_signals_doc` framing; a ghost can't be hired |
| Jun 23 | Honeypot consistency filter from Day 1 | DQ guard (>10% in top 100 = disqualified) |
| _…_ | | |
