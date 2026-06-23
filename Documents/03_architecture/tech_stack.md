# 03 · Tech Stack
### Every tool, where it runs, and why — the CPU-only, offline, reproducible stack

> A Tech Stack Decision Record. Each choice states the **role**, and the key ones state the **rejected alternative** so the trade-off is explicit (useful for the Stage-5 interview). The north star: **local, CPU, offline, reproducible — no hosted LLM or GPU anywhere in the ranking pipeline.**

---

## 1. Stack at a glance

| Layer | Choice | Role |
|---|---|---|
| Language / runtime | **Python 3.11+** | the engine |
| Env & deps | **uv** (+ lockfile) | reproducible fresh-clone installs |
| Data wrangling | **Polars** (+ streaming `json`/`orjson`) | fast, low-memory ETL over 487 MB |
| Contracts | **Pydantic v2** | typed data contracts → testable + explainable |
| Embeddings (offline) | **local sentence model** — `bge-small-en-v1.5` or `all-MiniLM-L6-v2` (384-dim, CPU) | dense retrieval vectors |
| Sparse / lexical | **`bm25s`** (in-process) + **RRF** | exact must-have recall |
| Vector search (rank time) | **NumPy brute-force cosine** | 100k × 384 matvec = ms; no DB/infra |
| Ranking — Tier A | **weighted linear scorer** (`Σ wᵢ·subscoreᵢ`) | transparent default |
| Ranking — Tier B | **LightGBM LambdaMART** (`objective="lambdarank"`) | learned upgrade, CPU, ms inference |
| Explainability | **score decomposition + extractive evidence**; **TreeSHAP** (`pred_contrib=True`) for Tier-B | faithful, non-LLM reasoning |
| Storage / artifacts | **Parquet + `.npy` + pickled BM25** | flat files, ≤5 GB, no server |
| Evaluation | **custom NDCG/MAP/MRR** + `scikit-learn`; **LLM-as-judge offline** (dev-only) | label-free triangulated eval |
| Config | **pydantic-settings + YAML + `.env`** | no magic constants; tunable weights |
| Quality | **pytest · ruff** | the production-ready tax |
| Repro / delivery | **Docker** + **fixed seeds** | one-command, byte-exact reproduction |
| Sandbox | **HuggingFace Spaces** (or Colab) | required ≤100-candidate demo |

### Mapped to the 6 architecture layers

| Layer | Tools |
|---|---|
| **0 · Data** | Python · Polars · orjson · Pydantic |
| **1 · Offline indexing + JD** | local embedding model (bge-small / MiniLM) · bm25s (build) · Polars · Pydantic |
| **2 · Online cascade** | NumPy (cosine) · bm25s (query) · RRF · weighted scorer (Tier-A) · LightGBM LambdaMART (Tier-B) |
| **3 · Explainability** | score decomposition · extractive nearest-evidence (NumPy) · TreeSHAP · template NLG |
| **4 · Eval harness** *(offline)* | custom NDCG/MAP/MRR · scikit-learn · LLM-judge (dev-only) · matplotlib · keyword baseline |
| **5 · Delivery** | uv · Docker · fixed seeds · pytest · ruff · HF Spaces / Colab |

---

## 2. Where each tool runs — offline vs online

| | **OFFLINE** (`build_artifacts.py`, once, no time cap) | **ONLINE** (`rank.py`, ≤5 min, CPU, no net) |
|---|---|---|
| Tools | Polars, local embedding model, bm25s (build), LightGBM (train), LLM-judge (eval) | NumPy, bm25s (query), the trained tree / weights, Pydantic |
| Network | allowed (we still avoid it) | **OFF** |
| GPU | allowed (we still avoid it) | **none** |
| Output | `features.parquet`, `V.npy`, `bm25.pkl`, `role_spec.json`, `q.npy`, model | `submission.csv` |

> The embedding model, the BM25 build, and any LightGBM training all live **offline**. At rank time the stack shrinks to NumPy + lookups → trivially inside the budget.

---

## 3. Key decisions (choice · why · rejected)

- **Embeddings: local CPU model** — *why:* reproducible with no key/net, and it's the latency-quality discipline the JD tests. *Rejected:* OpenAI embeddings (network + key fragility, breaks Stage-3 repro).
- **Vector search: NumPy brute force** — *why:* at 100K a full matvec is milliseconds and **exact**. *Rejected:* FAISS/HNSW (approximation error + infra for zero benefit at this scale).
- **Datastore: flat files** — *why:* one folder of artifacts, no service to stand up, fully reproducible. *Rejected:* Postgres+pgvector (infra overkill; can't run in the offline sandbox cleanly).
- **Ranking: weighted (Tier-A) → LambdaMART (Tier-B)** — *why:* ship the transparent baseline, upgrade to the learned ranker if eval says it helps; both CPU/offline at inference. *Rejected:* live LLM re-ranking (illegal at rank time, won't scale).
- **Orchestration: plain Python** — *why:* explicit control flow we can explain to judges. *Rejected:* LangChain/LangGraph (hides the logic we're scored on explaining; the JD penalizes framework glue).
- **Explainability: non-LLM extractive** — *why:* faithful by construction, can't hallucinate. *Rejected:* LLM-generated rationales (hallucination + faithfulness + rank-consistency risk).

---

## 4. What we deliberately DON'T use (and why)

| Not using | Why |
|---|---|
| **OpenAI / Anthropic / any hosted LLM at rank time** | banned by the rules; doesn't scale (JD's own point) |
| **GPU** | banned at ranking; not needed (small CPU model handles 100K offline) |
| **Postgres / pgvector** | infra overkill; breaks clean offline reproduction |
| **FAISS / HNSW / ANN** | unnecessary at 100K; adds approximation + infra |
| **LangChain / LangGraph / agent frameworks** | hides control flow; the JD penalizes framework enthusiasts |
| **Fine-tuning** | no labels, no time, high risk; grounding + good features get us there |
| **React / FastAPI at rank time** | the deliverable is a CSV; a tiny sandbox demo is all that's needed |

> Everything is **local, CPU, offline, reproducible** — a judge with no keys, no GPU, and no internet can re-run the entire pipeline.

➡ See `04_design` for the exact scoring math and repo layout, and `12_layer_tracker` for where each tool maps to a build layer.
