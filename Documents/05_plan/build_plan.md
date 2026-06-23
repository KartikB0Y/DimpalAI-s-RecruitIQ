# 05 · Plan
### Day-by-day to the June 28 deadline

> **Today: June 23, 2026. Deadline: June 28.** ~5 working days. The plan is a *walking skeleton first, depth second* — get an end-to-end valid `submission.csv` on Day 1, then make it good.

---

## Guiding rules

1. **End-to-end before deep.** A valid (if mediocre) CSV on Day 1 removes all deadline risk. Everything after is improvement.
2. **Every hour must move the score or the proof.** The score is `0.50·NDCG@10 + 0.30·NDCG@50 + 0.15·MAP + 0.05·P@10` → **top-10 quality dominates.**
3. **Commit real iteration.** Stage-4 checks git history for genuine progress, not a single dump. Commit small and often.
4. **Guard the DQ line.** Keep honeypots out of the top 100 from Day 1.

---

## Timeline

| Day | Date | Focus | Deliverable at end of day |
|---|---|---|---|
| **1** | Jun 23 | **Walking skeleton** | Repo scaffold; ingest 100k; build features + honeypot flags; naive score; **valid `submission.csv` passes `validate_submission.py`** |
| **2** | Jun 24 | **Retrieval + real scoring** | Offline local embeddings + BM25 + RRF; multi-signal `FitScore` with behavioral multiplier + penalties; top-100 looks defensible |
| **3** | Jun 25 | **Eval + tuning** | Local NDCG/MAP/P@k harness (LLM-as-judge offline + synthetic fits/non-fits); honeypot-rate self-check; tune weights; ablations |
| **4** | Jun 26 | **Reasoning + hero examples** | Deterministic grounded reasoning passing the 6 Stage-4 checks; 2–3 "keyword filter would've buried this" hero cases; baseline lift chart |
| **5** | Jun 27 | **Make it real** | Fresh-clone test (≤5 min CPU, no net); README + `submission_metadata.yaml`; **sandbox link** (HF Spaces/Colab); methodology deck → PDF |
| **+** | Jun 28 | **Submit (with buffer)** | Final validate → submit early in the day. Freeze; no risky last-minute changes |

---

## Priorities

**P0 — must exist (do first)**
- Ingest + feature engineering + **honeypot/consistency flags** (DQ guard)
- Offline embeddings + hybrid retrieval (recall — don't lose hidden gems)
- Multi-signal scoring + behavioral multiplier + dealbreaker penalties
- Valid CSV writer (exact spec) + `validate_submission.py` green
- Local eval harness (NDCG@10/@50, MAP, P@10) — our only feedback (no live leaderboard)

**P1 — wins points**
- Grounded deterministic reasoning (Stage-4) + variation/rank-consistency
- Hero examples + keyword-baseline lift chart
- README, metadata, sandbox link, methodology PDF
- Weight tuning + ablations

**P2 — only if time**
- CPU cross-encoder rerank (only if it fits 5-min budget)
- Fairness/bias audit artifact (cheap differentiation)
- Extra polish

**Skip:** live LLM calls at rank time · GPU · Postgres/pgvector · React UI · fine-tuning · agent frameworks.

---

## Definition of done (per component)

- **Ranker:** `rank.py` produces a spec-valid `submission.csv` in **<5 min on CPU, no network, ≤16 GB**, from a fresh clone.
- **Honeypots:** measured honeypot rate in our top 100 is **0** (well under the 10% DQ line).
- **Eval:** every claim in the deck traces to a recorded local metric.
- **Reasoning:** 10 random rows pass specific-facts / JD-connection / honest-concern / no-hallucination / variation / rank-consistency.
- **Repro:** a teammate who didn't build it runs one command and gets the same CSV.

---

## Risks & mitigations

| Risk | Mitigation |
|---|---|
| Runs over 5 min | Precompute everything offline; rank.py is pure NumPy + lookups; profile early |
| Honeypots in top 100 → DQ | Consistency filter from Day 1 + self-check before each submission |
| No ground-truth labels | Triangulate: offline LLM-judge + synthetic fits/non-fits + ablations |
| Only 3 submissions, no leaderboard | Validate locally; don't burn submissions experimenting |
| Flat git history flagged | Commit small/often with meaningful messages |
| Deadline slip | Walking skeleton Day 1; submit Jun 28 morning with buffer |

➡ Track execution in `08_trackers`. See `06_opportunity` for how we beat the field, and `07_kartik_expectations` for what we're graded on.
