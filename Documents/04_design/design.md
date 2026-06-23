# 04 · Design
### Scoring math, data contracts, the CPU-only stack, and the repo layout

> The "how it actually computes a number" doc. Everything here is CPU-only, offline-at-rank-time, and reproducible.

---

## 1. The scoring formula

For each candidate `c` against the RoleSpec `R`:

```
raw(c)      = Σ_category  w_category · subscore_category(c, R)        # interpretable weighted sum
avail(c)    = behavioral availability multiplier  ∈ [0.4, 1.0]
penalty(c)  = Σ dealbreaker penalties (consulting-only, research-only, title-chasing, CV/speech-only, …)
FitScore(c) = clamp( raw(c) · avail(c) − penalty(c) , 0, 1 )
honeypot(c) = consistency check → if impossible, force FitScore ≈ 0 (kept out of top 100)
```

### Subscores (each in [0,1], from precomputed features)

| Category | Weight | How the subscore is computed |
|---|---|---|
| `career_semantic_fit` | 0.32 | cosine(role passage, candidate passage) + boost if descriptions mention building ranking/search/recsys at a product co |
| `verified_skill_match` | 0.22 | fraction of JD must-haves present **and** backed by (duration_months>0 ∧ endorsements>0 ∧ assessment≥threshold) |
| `seniority_fit` | 0.14 | triangular function peaking at 6–8 yrs, tapering across 5–9, penalized outside |
| `domain_match` | 0.12 | NLP/IR/retrieval presence in skills + field_of_study + descriptions |
| `engineering_proof` | 0.08 | normalized github_activity_score + OSS/certs + external-validation signals |
| `location_logistics` | 0.12 | India + (Noida/Pune/metro) or willing_to_relocate; notice-period bonus/penalty |

### Behavioral multiplier (from `redrob_signals`)

```
avail = base(0.4)
      + 0.25·recency(last_active_date)          # logged in recently?
      + 0.15·open_to_work_flag
      + 0.20·recruiter_response_rate            # actually reachable?
      → clamped to [0.4, 1.0]
```
A perfect-on-paper ghost (stale + 5% response) lands near 0.4× — exactly the JD's instruction.

### Dealbreaker penalties (subtractive, tunable)
consulting-only career · research-only / no production · title-chasing (avg tenure <18mo across rising titles) · CV/speech/robotics without NLP/IR · senior-not-coding-18mo · non-India-no-relocate.

> Every weight, threshold, and penalty lives in `config.yaml`. Nothing is a magic number in code → easy to tune against local eval, easy to explain at the interview.

---

## 2. Data contracts (typed, Pydantic)

```python
class CandidateProfile(BaseModel):   # normalized record
    candidate_id: str
    headline: str | None
    summary: str | None
    years_of_experience: float
    current_title: str
    career_history: list[Experience]
    education: list[Education]
    skills: list[Skill]
    signals: RedrobSignals
    profile_passage: str             # NL passage built from real fields (embedded)

class FeatureVector(BaseModel):      # transparent, named — backbone of explainability
    verified_skill_coverage: float
    relevant_years: float
    inferred_seniority: str
    trajectory_score: float
    product_vs_services: float
    domain_match: float
    availability: float
    eng_proof: float
    honeypot_flags: list[str]        # non-empty ⇒ exclude from top 100

class ScoredCandidate(BaseModel):
    candidate_id: str
    fit_score: float
    subscores: dict[str, float]      # the numeric "why"
    reasoning: str                   # the narrated "why" (grounded, deterministic)
    concerns: list[str]              # honest gaps
```

`subscores` + grounded `reasoning` make explainability **structural**, not bolted on.

---

## 3. Deterministic reasoning generator (no LLM at rank time)

A template engine that selects clauses from the candidate's **real** fields, ordered by what drove the score:

> *"ML Engineer, 6.4 yrs; built a product recommendation system at [product co] (matches the JD's ranking/search ask); 4 verified must-have skills (assessment-backed); active this week. Concern: 90-day notice."*

Rules enforced: cite only facts present in the profile (zero hallucination), include a concern when subscores reveal a gap, vary phrasing by which subscores dominate, and **scale tone to rank** (rank-95 ⇒ "adjacent skills, included as filler"). This passes the Stage-4 reasoning checks (specific facts · JD connection · honest concerns · no hallucination · variation · rank-consistency).

---

## 4. The CPU-only stack

| Layer | Choice | Why |
|---|---|---|
| Language | **Python 3.11+** | ecosystem |
| Env/deps | **uv** + lockfile | reproducible fresh-clone installs |
| Data | **Polars** / stdlib `json` streaming | fast, low-memory over 487 MB |
| Contracts | **Pydantic v2** | typed, testable, explainable |
| Embeddings (offline) | **local sentence model** (e.g. `bge-small`/`e5-small`, CPU-friendly) cached to `.npy` | no API, no GPU at rank time |
| Sparse | **`bm25s`** (in-process) + RRF | exact must-have recall |
| Vector search (rank time) | **NumPy brute-force cosine** (100k × dim) | fits budget; no DB/infra |
| Storage | **Parquet + .npy + pickled BM25** | flat files, ≤5 GB, no server |
| Eval | custom **NDCG/MAP/P@k** harness + synthetic checks | no ground truth → triangulate |
| Config | **pydantic-settings + YAML** | tunable weights, no magic constants |
| Quality | **pytest · ruff** | the production-ready tax |
| Sandbox demo | **HF Spaces / Colab** on ≤100-candidate sample | Stage-3 requirement |

No Postgres, no pgvector, no GPU, no hosted LLM, no React-at-rank-time. Boring, debuggable, reproducible.

---

## 5. Repo layout

```
dimpalai-recruit-iq/
├── README.md                  # problem, ONE reproduce command, results
├── pyproject.toml / uv.lock   # pinned deps
├── submission_metadata.yaml   # required metadata
├── config/config.yaml         # weights, thresholds, k, paths
├── data/                      # (gitignored) candidates.jsonl
├── artifacts/                 # precomputed: features.parquet, vectors.npy, bm25/
├── src/recruit_iq/
│   ├── ingest.py              # normalize + validate
│   ├── features.py            # feature engineering + honeypot flags
│   ├── represent.py           # profile passages
│   ├── embed.py               # OFFLINE local embeddings
│   ├── jd.py                  # JD → RoleSpec + weights
│   ├── retrieve.py            # dense + BM25 + RRF
│   ├── score.py               # subscores + multiplier + penalties
│   ├── reason.py              # deterministic reasoning
│   └── models.py              # Pydantic contracts
├── scripts/
│   ├── build_artifacts.py     # OFFLINE (slow OK): make artifacts/
│   └── rank.py                # ONLINE (≤5 min): artifacts → submission.csv
├── eval/                      # NDCG/MAP/P@k + synthetic + honeypot-rate self-check
└── tests/                     # unit + smoke
```

**The reproduce command:** `python scripts/rank.py --candidates ./data/candidates.jsonl --out ./submission.csv`
(artifacts built once beforehand via `build_artifacts.py`, documented as pre-computation).

➡ See `05_plan` for the day-by-day build order.
