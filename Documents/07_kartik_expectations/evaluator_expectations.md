# 07 · Expectations — The Evaluators (Redrob)
### Exactly how this is scored, and the 5-stage gauntlet we must clear

> Build for the rubric, not for our ego. Every engineering decision should map to a point on the scoreboard or a stage we must survive.

---

## 1. The quantitative score (Stage 2 — the gate)

Your top-100 ranking is scored against a **hidden ground truth** with relevance tiers:

| Metric | Weight | What it measures |
|---|---|---|
| **NDCG@10** | **0.50** | Quality of your top-10 picks |
| **NDCG@50** | **0.30** | Quality of your top-50 picks |
| **MAP** | **0.15** | Precision across all relevance levels |
| **P@10** | **0.05** | Fraction of top-10 that are "relevant" (tier ≥3) |

```
Final = 0.50·NDCG@10 + 0.30·NDCG@50 + 0.15·MAP + 0.05·P@10
```

**Implication:** 80% of the score is top-10 + top-50 ordering. **Get the top 50 right; the tail barely matters.** Scoring happens **once**, after close — **no live leaderboard, no feedback.** Tie-breaks: higher P@5 → higher P@10 → earlier timestamp.

> Honeypots = tier 0. Ranking them high *directly* lowers NDCG/MAP **and** risks the Stage-3 DQ. Two reasons to keep them out.

---

## 2. The 5-stage evaluation gauntlet

| Stage | What happens | What eliminates you |
|---|---|---|
| **1 · Format validation** | Auto-validator on every submission | Any spec violation (wrong rows/ranks/dups/encoding) |
| **2 · Scoring** | Composite on full hidden ground truth | Score below the advancement cutoff |
| **3 · Code repro + honeypot** | Top-N repos re-run in sandboxed Docker (5 min, 16 GB, no GPU, no net) | Can't reproduce in limits; **honeypot rate >10% in top 100**; missing/fabricated repo |
| **4 · Manual review** | Reasoning quality (6 checks); methodology coherence; **git-history authenticity**; code quality | Failed reasoning checks; flat git history; codebase is "just LLM API calls" |
| **5 · Defend-your-work** | 30-min video call with Redrob engineering | Can't explain architecture; contradicts your code; clearly didn't build it |

> AI tools are **allowed and expected**. The pipeline is designed so AI-assisted work with real engineering passes, and AI-only "paste-and-pray" fails at Stages 3–5. Declare AI use honestly.

---

## 3. The Stage-4 reasoning checks (the `reasoning` column)

They sample 10 random rows and check each:

| Check | What they want |
|---|---|
| Specific facts | references real profile facts (years, title, named skills, signal values) |
| JD connection | ties to specific JD requirements, not generic praise |
| Honest concerns | acknowledges gaps where the candidate has them |
| No hallucination | every claim exists in the profile — **fabricated skills = red flag** |
| Variation | the 10 reasonings are substantively different (not templated) |
| Rank consistency | tone matches rank (no glowing rank-95, no critical rank-5) |

Our deterministic reasoning generator (`04_design` §3) is built to pass all six.

---

## 4. How each of our choices earns its place

| Expectation | Where we earn it |
|---|---|
| **Strong NDCG@10/@50** | Hybrid recall + multi-signal scoring + trap removal → defensible top 50 |
| **MAP / P@10** | Verified-skill + behavioral filtering keeps relevant (tier ≥3) candidates high |
| **Reproducible in limits** | Offline pre-compute; `rank.py` = pure CPU NumPy + lookups, <5 min, no net |
| **Honeypot rate ≤10%** | Consistency filter + pre-submit self-check → target **0** |
| **Reasoning quality** | Field-grounded, varied, rank-consistent generator |
| **Git authenticity** | Small, frequent, meaningful commits across the 5 days |
| **Defend the work** | No magic numbers — every weight/threshold in config, explainable from memory |

---

## 5. What gets submitted (all required)

1. **`submission.csv`** — top-100, exact format.
2. **Portal metadata** — team, contacts, **GitHub repo URL**, **sandbox link**, AI-tools declaration, compute summary, methodology summary.
3. **Code repo** — README with the single reproduce command, full source, precomputed artifacts (or a script to build them), pinned deps, `submission_metadata.yaml`.
4. **Methodology deck → PDF.**

➡ Tracked live in `08_trackers/expectation_tracker.md`.
