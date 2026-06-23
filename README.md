# DimpalAI Recruit IQ — Intelligent Candidate Discovery

> Rank the top-100 best-fit candidates for one job description out of a 100,000-candidate pool — by **fit and meaning, not keywords** — with a grounded, honest reason for each.
> Built for **India Runs · Track 1** (problem owned by Redrob AI).

---

## What this is

An explainable, **CPU-only, offline** ranking engine. It reads a complex job description, reasons over career history + skills + behavioral signals, keeps the dataset's traps (keyword-stuffers, honeypots, inactive ghosts) out of the top, and emits a ranked CSV.

- **No GPU, no hosted-LLM calls, no network at ranking time** — the ranking step runs in **<5 min on CPU with ≤16 GB RAM**.
- Heavy work (embeddings, indexes) is **pre-computed offline**; the live ranker is pure NumPy + lookups.

## Quickstart

```bash
# 1. install (uv)
uv sync

# 2. build artifacts once (offline — may exceed 5 min)
python scripts/build_artifacts.py --candidates <path>/candidates.jsonl

# 3. produce the ranked submission (online — <5 min, CPU, no network)
python scripts/rank.py --candidates <path>/candidates.jsonl --out ./submission.csv

# 4. validate before submitting
python validate_submission.py submission.csv
```

## Repository layout

```
src/recruit_iq/      # the engine (ingest → features → embed → retrieve → score → reason)
scripts/             # build_artifacts.py (offline) · rank.py (online → submission.csv)
config/config.yaml   # weights, thresholds, paths (no magic constants)
eval/                # NDCG/MAP/MRR harness + honeypot self-check (offline)
tests/               # unit + smoke
Documents/           # methodology & design (the "why")
```

## Approach (one paragraph)

A recall-first cascade: offline local embeddings + BM25 retrieve a shortlist; a transparent multi-signal score (verified skills · career-history semantic fit · seniority · behavioral availability multiplier · dealbreaker penalties) ranks them; a hard consistency filter keeps honeypots out of the top-100; and a **non-LLM, extractive** reasoning layer writes each candidate's grounded justification from their own fields. Full methodology in [`Documents/`](Documents/).

## Reproducibility & compute

CPU-only · offline at rank time · fixed seeds (byte-for-byte reproducible CSV). See [`submission_metadata.yaml`](submission_metadata.yaml).

## AI tools

AI assistance was used during development (declared honestly in `submission_metadata.yaml`). The ranking pipeline itself contains **zero** LLM/API calls.
