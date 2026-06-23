# 02 · Research — Job Description Decoded
### The one role we rank against, turned into a machine-usable spec (RoleSpec)

> The role: **Senior AI Engineer — Founding Team @ Redrob AI** (Series A, talent-intelligence platform). Pune/Noida, hybrid, 5–9 yrs. The JD is unusually candid — it even has a section addressed to hackathon participants telling us the traps.

---

## The JD's own statement of "the right answer"

> *"The right answer is NOT 'find candidates whose skills section contains the most AI keywords.' That's a trap we've explicitly built into the dataset. The right answer involves reasoning about the gap between what the JD says and what it means. A Tier-5 candidate may not use the words 'RAG' or 'Pinecone', but if their career history shows they built a recommendation system at a product company, they're a fit. A candidate who has all the AI keywords but whose title is 'Marketing Manager' is not a fit. Also weigh behavioral signals — a perfect-on-paper candidate who hasn't logged in for 6 months with a 5% response rate is, for hiring purposes, not actually available."*

This paragraph is the rubric in disguise. Everything below operationalizes it.

---

## Must-haves (the gate)

- **Production embeddings-based retrieval** (sentence-transformers / OpenAI / BGE / E5 — model doesn't matter, *production* experience does; handled drift, index refresh, retrieval-quality regression).
- **Production vector DB / hybrid search** (Pinecone, Weaviate, Qdrant, Milvus, OpenSearch, Elasticsearch, FAISS).
- **Strong Python** (they explicitly care about code quality).
- **Evaluation frameworks for ranking** (NDCG, MRR, MAP, offline↔online correlation, A/B).
- **Shipped ≥1 end-to-end ranking / search / recommendation system to real users at meaningful scale.**

## Nice-to-have (boost, don't gate)

LLM fine-tuning (LoRA/QLoRA/PEFT) · learning-to-rank (XGBoost/neural) · HR-tech/recruiting/marketplace domain · distributed systems / large-scale inference · open-source contributions.

## Deal-breakers (penalize hard / exclude)

| Deal-breaker | Signal in data |
|---|---|
| Pure **research/academic**, no production | titles like "AI Research Engineer", academic institutions, research-only descriptions |
| **AI exp = only recent (<12mo) LangChain→OpenAI**, no pre-LLM ML | short AI tenure + framework-only skills |
| Senior **not coding in 18 months** (pure "architect"/"tech lead") | title drift to management, no hands-on description |
| **Title-chaser** — job-hop ~every 1.5 yrs for title bumps | short `duration_months` across rising titles |
| **Framework enthusiast** — LangChain-tutorial profile | skill list = frameworks, no systems depth |
| **Consulting-only career** (TCS/Infosys/Wipro/Accenture/Cognizant/Capgemini) | every `career_history.company` is a services firm |
| **CV / speech / robotics primary** without NLP/IR | skills = Image Classification/Speech Recognition, no NLP/retrieval |
| Closed-source-only 5+ yrs, no external validation | no GitHub, no OSS/certs/talks |
| **Outside India** (no visa sponsorship) | `country != India` and not relocating |

## Soft factors

- **Ideal:** 6–8 yrs total, 4–5 in applied ML at **product** companies.
- **Location:** Pune/Noida preferred; Hyderabad, Mumbai, Delhi NCR, Bangalore welcome; willing-to-relocate counts.
- **Notice period:** <30 days ideal; 30+ raises the bar.
- **Availability:** down-weight stale/unresponsive profiles.

---

## RoleSpec → category weights (role-aware)

Because this JD stresses *systems experience + production + availability* over keywords, we tilt the weights accordingly. Starting proposal (tuned later against local eval — see `04_design`):

| Category | Weight | Why this weight |
|---|---|---|
| **Career-history semantic fit** (built ranking/search/recsys at product co) | **0.32** | The JD's #1 "right answer" signal; the Tier-5 detector |
| **Verified skill match** (proof-backed) | **0.22** | Must-have skills, but only if backed by assessment/duration |
| **Seniority / experience fit** (5–9, ideal 6–8) | **0.14** | A band filter; over/under penalized |
| **Domain / NLP-IR relevance** | **0.12** | NLP/IR/retrieval in field & work |
| **Engineering proof** (GitHub/OSS/external validation) | **0.08** | JD explicitly values it |
| **Location / logistics fit** | **0.12** | India + metro/relocate; notice period |
| **Behavioral availability** | **×0.4–1.0 multiplier** | Applied on top — a ghost can't be hired |
| **Penalties** (consulting-only, research-only, title-chasing, CV/speech-only, honeypot) | **subtractive / exclude** | Enforces the dealbreakers |

> The weights live in config so they're a tuning knob, not buried in code. The behavioral signal is a **multiplier**, not an additive term — exactly how the `redrob_signals_doc` frames it.

➡ See `03_architecture` for how these become a runnable, offline, CPU-only pipeline.
