# 12 · Layer Tracker
### Per-layer build status + the locked design decision for each (your Stage-5 defense)

> The architecture has 6 layers (0–5). This tracks whether each is built, the **one decision we locked** for it, the key risk, and what "done" means. The "locked decision" column doubles as your **interview answer** — what you'll defend at Stage 5.
> Legend: ⬜ not started · 🟡 in progress · ✅ done · ⚠️ at risk
>
> _Last updated: June 23, 2026 (Day 0)_

---

| Layer | Locked design decision (defend this) | Key risk | Done when… | Status |
|---|---|---|---|---|
| **0 · Data** | Stream-read 487 MB JSONL, validate against schema, quarantine bad rows | encoding / missing fields | 100k loaded, 0 crashes | ⬜ |
| **1 · Offline indexing + JD** | Precompute features + **local CPU embeddings** + BM25; parse the 1 JD → RoleSpec + precompute its query vector | embedding step slow (offline, OK) | artifacts exist & reload | ⬜ |
| **2 · Online cascade (L0–L3)** | L0 dense+BM25 → **RRF** → L1; L2 score: **Tier-A weighted** (default) / **Tier-B LightGBM LambdaMART** (upgrade); L3 **honeypot guard** | runtime > 5 min | top-100 in <5 min CPU | ⬜ |
| **3 · Explainability** | **Non-LLM extractive** — decomposition + nearest-evidence sentence + matched skills; **TreeSHAP** for Tier-B | reads robotic | 6 Stage-4 checks pass | ⬜ |
| **4 · Evaluation harness** | **Triangulated, label-free** — rule-gold + LLM-judge pseudo-labels + synthetic anchors + keyword baseline; NDCG/MAP/MRR | overfit to the judge | metrics + ablations recorded | ⬜ |
| **5 · Delivery** | Commit artifacts + Dockerfile + 1-command repro + fixed seeds; HF/Colab sandbox; ≤10-slide deck | non-reproducible | fresh-clone green | ⬜ |

---

## Why each decision (the 30-second interview answers)

- **L1 local embeddings, not OpenAI** → reproducible (no key/net), and it's the latency-quality discipline the JD tests.
- **L0 brute-force NumPy, not FAISS** → at 100K a full matvec is milliseconds; ANN adds error + infra for zero benefit. Knowing *when not* to reach for the heavy tool is the senior signal.
- **L2 behavioral as a multiplier, not a feature** → a perfect-on-paper ghost who can't be reached isn't hireable; the signals doc frames it as a modifier.
- **L3 non-LLM explanation** → the explanation is the score decomposition + the candidate's own words → faithful by construction, can't hallucinate.
- **L4 triangulated eval** → no ground-truth labels, so we trust only what independent proxies agree on; hard rules (traps) don't depend on any proxy.
- **L5 committed artifacts + Dockerfile** → makes Stage-3 reproduction one command and impossible to fail on environment.

## Build-component checklist (rolls into `08_trackers/progress_tracker`)

- ☐ ingest · ☐ features · ☐ honeypot flags · ☐ passages · ☐ embeddings · ☐ BM25
- ☐ RoleSpec + query vector · ☐ retrieve+RRF · ☐ Tier-A scorer · ☐ Tier-B LambdaMART
- ☐ honeypot guard · ☐ reasoning (extractive) · ☐ TreeSHAP · ☐ eval harness · ☐ pseudo-labels
- ☐ keyword baseline + lift · ☐ Dockerfile · ☐ sandbox · ☐ README/metadata · ☐ deck
