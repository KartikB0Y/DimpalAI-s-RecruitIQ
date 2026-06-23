# 06 · Opportunity
### How DimpalAI Recruit IQ wins — not just competes

> Companion to `07_kartik_expectations` (what we're graded on). This is about **where to spend the ~5 days so the score moves the most**, and how to beat the predictable field.

---

## 1. The thesis (one breath)

> We win by reading **career history and behavior**, not skill keywords — so we catch the great candidates the dataset hides and refuse the traps it plants — and we **prove** it with a local eval + a keyword-baseline lift chart.

The score is **top-10-dominated** (`0.50·NDCG@10`). So: get the top ~50 ordering right and keep every trap out of it. That's the entire game.

---

## 2. Read of the field (what most teams will do)

| Most teams will… | Result | Our counter-move |
|---|---|---|
| Embed profiles + cosine-similarity to the JD | Fuzzy keyword match → ranks **keyword-stuffers** at the top → tanks NDCG and risks honeypot DQ | **Verified** skill match + career-history semantics + behavioral multiplier |
| Read only `skills` + `current_title` | Miss the **plain-language Tier-5s** (the hidden gems) | Embed the **career descriptions**; reward "built recsys/search at a product co" |
| Ignore behavioral signals (harder) | Rank ghosts who can't be hired | Availability multiplier — the JD's explicit instruction |
| Not check for impossible profiles | **Honeypots in top 100 → disqualified** | Consistency filter + honeypot-rate self-check |
| Try to call an LLM per candidate | Blows the 5-min/no-network budget → Stage-3 DQ | Offline pre-compute + a fast CPU ranker |
| Submit many variations hoping for feedback | No live leaderboard; 3-submission cap wasted | Validate **locally**; submit deliberately |

**Where the bar is low and we leap it:** trap-awareness, behavioral signals, local eval, and "does it actually run in the sandbox."

---

## 3. Plays by judging surface

**Quantitative score (Stage 2 — the gate):**
- Optimize **top-10/top-50 ordering** explicitly; tune weights against the local harness.
- Hybrid recall so no hidden gem is lost before scoring.
- Keep traps out → protects NDCG *and* avoids the honeypot DQ.

**Code reproduction (Stage 3):**
- `rank.py` runs in <5 min CPU/no-net from a fresh clone. Test it on a clean machine.
- A real **sandbox link** that runs on a ≤100-candidate sample.

**Manual review (Stage 4):**
- Grounded, varied, rank-consistent reasoning (cheap, high-signal).
- **Real git history** — small, frequent, meaningful commits.

**Defend-your-work interview (Stage 5):**
- Every design choice is explainable (that's why nothing is a magic number). We can defend recall-first, the behavioral multiplier, and the honeypot logic from memory.

---

## 4. The hero examples (engineer these deliberately) ⭐

The most persuasive artifacts for the deck & interview — manufactured from the real data:

1. **Title mismatch** — a "Software Engineer" whose career history shows they *built a recommendation system at a product company*. Keyword filter: buried. Us: top 10, with the evidence quoted.
2. **Vocabulary mismatch** — describes "built retrieval over user docs" vs the JD's "embeddings-based retrieval." Semantic match catches it.
3. **The stuffer we rejected** — an "HR Manager with 9 AI skills" (the sample-submission rank-1 trap) that we correctly push **down**, with the reason ("skills unbacked by assessment/career; non-engineering trajectory").
4. **The behavioral flip** — two near-identical profiles; we rank the active, responsive one above the 6-months-stale ghost.

> These four + the keyword-baseline lift chart **are** the pitch.

---

## 5. Effort / ROI allocation

| Investment | Score ROI | Priority |
|---|---|---|
| Feature mining (career + behavioral) | Highest (drives NDCG) | **P0** |
| Hybrid retrieval + multi-signal scoring | Highest | **P0** |
| Honeypot/consistency filter | Avoids DQ (infinite ROI) | **P0** |
| Local eval harness | The only feedback we get | **P0** |
| Grounded reasoning + hero examples | High (Stage 4 + deck) | **P1** |
| README/metadata/sandbox/PDF | Required to not be DQ'd | **P1** |
| Cross-encoder, fairness audit | Low marginal | **P2** |
| Live LLM, GPU, fine-tuning, frameworks | Negative (illegal/over-eng) | **Skip** |

**Rule:** if an hour doesn't move top-k ordering, keep traps out, or prove those — it's P2 or skip.

---

## 6. India-fit / fairness as positioning

A hiring-AI company is sensitive to bias. Cheap differentiation: **avoid pedigree proxies** (don't boost elite colleges via `education.tier`), reward **skill + real work over title**, and ship one short fairness-audit artifact (ranking distribution across location/college-tier). On-thesis for a "Bharat-first" event — and it reads as maturity the field won't show.

---

## 7. Win condition

We're ready when: the **top-10 would make a real recruiter nod**, we have **≥2 hero candidates** keyword filters miss, **honeypot rate in top 100 = 0**, every pick has a **grounded reason**, the **baseline lift is quantified**, and `rank.py` **runs from a fresh clone in <5 min**.

➡ See `07_kartik_expectations` for the exact rubric & stages we're scored against, and `08_trackers` to track readiness.
