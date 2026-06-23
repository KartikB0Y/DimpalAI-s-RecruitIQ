# 09 · Concepts & Depth Dial
### The vocabulary of this project, and exactly how deep we go in each area

> A reference sheet so every term in the architecture/design docs is defined, and so we're explicit about *how far* we go in NLP, embeddings, and ranking. Tied to what the JD actually rewards: **systems + evaluation depth, not model-training bling.**

---

## 1. The one mental model: Extractive vs Abstractive

- **Extractive / structured** = select and decompose *real* evidence (scores, fields, sentences). **Faithful by definition.** Everything we build is this.
- **Abstractive** = generate new prose (an LLM). Fluent, but can hallucinate. We keep it out of the ranking + explanation pipeline.

---

## 2. Glossary

### Retrieval / Information Retrieval (IR)
| Term | Meaning |
|---|---|
| **Cascade / multi-stage ranking** | recall-first → precision-later: cheap retrieval narrows millions to thousands, expensive scoring ranks the survivors |
| **Dense retrieval (bi-encoder)** | embed query & doc separately, compare by cosine — catches *meaning* keywords miss |
| **Sparse / lexical retrieval** | term-matching; **BM25** is the standard — catches exact must-have tokens |
| **Hybrid retrieval** | combine dense + sparse (they catch different things) |
| **RRF (Reciprocal Rank Fusion)** | parameter-light way to fuse two ranked lists by `Σ 1/(k+rank)` |
| **ANN (HNSW / IVF / FAISS)** | approximate nearest-neighbour index for huge corpora — **we don't need it** at 100K (brute-force NumPy is faster & exact) |

### Embeddings / NLP
| Term | Meaning |
|---|---|
| **Sentence embedding** | a vector for a whole passage (Sentence-Transformers / SBERT) |
| **Bi-encoder vs cross-encoder** | bi = fast, separate encodings (recall); cross = slow, joint encoding (precision rerank) |
| **Pooling / L2-normalize / cosine** | how you turn token vectors into one vector and compare them |
| **Matryoshka embeddings** | truncatable dims (use 384 of 768 with little loss) |
| **CPU models** | `bge-small-en-v1.5`, `all-MiniLM-L6-v2`, `e5-small-v2` (all 384-dim, run on CPU) |

### Ranking models / Learning-to-Rank (LTR)
| Term | Meaning |
|---|---|
| **Pointwise / pairwise / listwise** | three ways to learn a ranking (predict score / predict order of pairs / optimize the whole list) |
| **LambdaMART** | gradient-boosted trees optimizing a ranking loss — the production workhorse; **LightGBM** `objective="lambdarank"`; CPU, ms inference |
| **Weighted linear scoring** | `Σ wᵢ·subscoreᵢ` — our transparent baseline (Tier-A) |
| **TreeSHAP** | exact per-feature attributions for tree models (LightGBM `pred_contrib=True`) — keeps Tier-B explainable |

### Evaluation
| Term | Meaning |
|---|---|
| **NDCG@k** | graded-relevance, position-discounted quality of the top-k (the headline metric — 80% of our score) |
| **MAP** | mean average precision across relevant items |
| **MRR** | 1 / rank of the first relevant item |
| **P@k** | fraction of top-k that are "relevant" (tier ≥3) |
| **recall@k** | fraction of all relevant items captured by retrieval |
| **Offline→online correlation** | does an offline metric gain survive in production? (we reason about it; can't measure directly) |
| **LLM-as-judge / pseudo-labels** | use an LLM offline to grade a sample → proxy ground truth (since real labels are hidden) |
| **Ablation** | drop a component, re-measure → proves each part earns its place |

### Engineering
`Polars` (fast ETL) · `Pydantic` (typed contracts) · `NumPy` (the rank-time engine) · `bm25s` · `LightGBM` · `uv` (repro) · `pytest`/`ruff` · `Docker` (sandbox + Stage-3 repro).

---

## 3. The depth dial — how far we go (rated /10)

| Area | Depth | Why this level |
|---|---|---|
| **Ranking-systems design** | **9/10** | the whole game — cascade, fusion, multi-signal, traps |
| **Evaluation methodology** | **9/10** | the JD's explicit ask *and* the literal scoring function |
| **Hybrid retrieval** | **8/10** | dense + BM25 + RRF is the recall backbone |
| **Embeddings (applied)** | **7/10** | use pretrained well; no training |
| **Learning-to-rank** | **6/10** | LambdaMART on pseudo-labels as the upgrade tier |
| **NLP / text processing** | **5/10** | normalization + passage construction; nothing exotic |
| **Model training / fine-tuning** | **2/10 (deliberately)** | JD penalizes framework/fine-tune theater; no labels, no time |
| **Live MLOps / serving** | **3/10** | offline batch; we *discuss* drift/A-B, don't operate it |

> The shape of this dial — **deep on systems + evaluation, shallow on model-training bling** — *is* the JD's stated preference ("systems, not frameworks"). It's a feature, not a gap.

➡ See `03_architecture` for where these concepts assemble, and `04_design` for the exact math.
