# 03 · Architecture
### The constrained system design — offline pre-compute + a fast, offline CPU ranker

> ⚠️ This supersedes the original pre-data blueprint. The contest rules make a live-LLM pipeline **illegal at ranking time**. This is the design that actually fits the rules and still wins.

---

## 1. The constraint that shapes everything

From `submission_spec` §3 (the ranking step that produces `submission.csv`):

| Constraint | Limit |
|---|---|
| Runtime | **≤ 5 minutes wall-clock** |
| Memory | **≤ 16 GB RAM** |
| Compute | **CPU only — no GPU** |
| Network | **OFF — no OpenAI/Anthropic/any hosted API** |
| Disk | ≤ 5 GB intermediate |

…enforced by reproducing your code in a sandboxed Docker. **But:** *"pre-computation may exceed the 5-minute window; only the ranking step must fit it."*

➡ **The whole architecture is a single idea: do the heavy, smart work OFFLINE and once; make the ranking step a fast, dumb, deterministic lookup-and-score.**

---

## 2. Two worlds: Offline vs Online

```
╔══════════════════ OFFLINE  (run once, slow OK, GPU/net OK on OUR machine) ═══════════════════╗
║                                                                                              ║
║  candidates.jsonl ──► 1. Ingest & normalize ──► 2. Feature engineering ──► 3. Build text     ║
║   (100k profiles)        (clean, typed)            (verified skills,         passages         ║
║                                                     seniority, trajectory,   per candidate    ║
║                                                     consistency flags)            │           ║
║                                                                                   ▼           ║
║                                                        4. Embed passages (local model)        ║
║                                                            → candidate_vectors.npy            ║
║                                                        5. Build BM25 sparse index             ║
║                                                                                   │           ║
║                            ARTIFACTS (committed/regenerated): features.parquet, ◄─┘           ║
║                            candidate_vectors.npy, bm25_index, role_spec.json                  ║
╚══════════════════════════════════════════════════════════════════════════════════════════════╝
                                          │  (artifacts on disk)
                                          ▼
╔════════════ ONLINE  (rank.py — ≤5 min, ≤16 GB, CPU only, NO network) ═════════════════════════╗
║                                                                                              ║
║  Load artifacts ──► 6. Retrieve (dense kNN + BM25, RRF fuse) → ~1,000 candidates              ║
║                     7. Score each on signal categories (from features.parquet)                ║
║                        + apply behavioral multiplier + dealbreaker penalties                  ║
║                     8. Honeypot / consistency filter (keep traps out of top 100)              ║
║                     9. Sort → take top 100 → 10. Generate deterministic reasoning             ║
║                                          │                                                    ║
║                                          ▼                                                    ║
║                                   submission.csv  (candidate_id, rank, score, reasoning)      ║
╚══════════════════════════════════════════════════════════════════════════════════════════════╝
```

The embedding model and all features are computed **offline**. At ranking time we only do **vector math + table lookups + arithmetic** — trivially inside 5 minutes on CPU.

---

## 3. Stage by stage

**Offline**

0. **Ingest & normalize** — parse JSONL, validate against the schema, coerce dates→durations, canonicalize skills/titles, null-aware handling. Quarantine malformed rows.
1. **Feature engineering** *(where the win lives)* — derive named, inspectable features per candidate: verified-skill coverage, relevant-years, inferred seniority, career trajectory, tenure stability, product-vs-services ratio, NLP/IR domain match, behavioral availability score, GitHub/OSS proof, and **consistency/honeypot flags**. (See `02_research` §6–7.)
2. **Profile passages** — a compact natural-language passage per candidate, built *only from real fields* (summary + role descriptions + verified skills). This is what we embed (better retrieval than embedding raw JSON).
3. **Embed** — a **local** sentence-embedding model (no API) → `candidate_vectors.npy`. Also embed the RoleSpec query passage.
4. **Sparse index** — BM25 over skills/titles/tools for exact must-have recall.

**Online (`rank.py`)**

5. **Retrieve (recall)** — dense kNN (cosine over precomputed vectors) + BM25, fused with **Reciprocal Rank Fusion** → a candidate shortlist (~1,000) so we never lose a hidden gem. (At 100k, brute-force NumPy kNN is fine within budget; no GPU/index server needed.)
6. **Multi-signal score (precision)** — `FitScore = Σ wᵢ·subscoreᵢ`, weights from the RoleSpec (`02_research`), each subscore in [0,1] from the precomputed features. Then **× behavioral multiplier** and **− dealbreaker penalties**.
7. **Honeypot / consistency filter** — drop or hard-penalize impossible profiles so none reach the top 100 (DQ guard).
8. **Rank & cut** — sort by score (tie-break by candidate_id asc, per spec), take top 100.
9. **Reasoning** — for each of the 100, generate a 1–2 sentence reason **deterministically from its own real fields** (no LLM): cites years, title, verified skills, the matching career evidence, and any honest concern. Tone scales with rank (rank-95 reads as "filler/adjacent", not glowing).

---

## 4. Why no live LLM (and why that's fine)

- **Rules forbid it** at ranking time (no network, 5 min for 100k).
- **It's the right engineering call anyway** — the JD literally says a system that calls an LLM per candidate *"cannot scale to a 200K pool in production."* Building the smart, cheap, scalable version is exactly what this employer is testing for.
- **We may still use an LLM OFFLINE** to *help author* the profile passages or sanity-check features — but the committed artifacts are static, and `rank.py` touches no network. (Declared honestly in metadata.)

---

## 5. What changed from the original (pre-data) plan

| Original blueprint | Status | Replacement |
|---|---|---|
| Claude Sonnet reasoning per candidate (live) | ❌ illegal at rank time | Deterministic, field-grounded reasoning generator |
| OpenAI embeddings at query time | ❌ network off | **Local** embedding model, precomputed offline |
| Postgres + pgvector, Docker DB | ❌ overkill / infra | Flat files: `.parquet` + `.npy` + BM25 index |
| FastAPI + React UI at rank time | ❌ not needed for CSV | Optional tiny **sandbox demo** only (Stage-3 requirement) |
| Langfuse / MLflow live tracing | ❌ network/infra | Local logging + a local eval harness |
| Cross-encoder reranker on GPU | ⚠️ optional | CPU reranker only if it fits 5-min budget; else skip |

**Kept from the original thinking:** recall-first cascade, hybrid dense+sparse retrieval, multi-signal interpretable scoring, evidence-grounded reasoning, bias-awareness, modular typed stages.

➡ See `tech_stack.md` (this folder) for the full, layer-by-layer tool list, and `04_design` for the exact scoring math, data contracts, and repo layout.
