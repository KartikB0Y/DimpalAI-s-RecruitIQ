# 13 · GitHub Commit Tracker
### When to commit, what to write, and the authenticity log (Stage-4 defense)

> Stage 4 explicitly eliminates *"flat git history with no iteration"* and *"a single dump."* So **how** you commit is graded, not just the final code. Authentic history = small, frequent, meaningful commits that tell the story of the build. This page is the plan + the log.
>
> _Last updated: June 23, 2026 (Day 0)_

---

## 1. The rules of authentic history

- **Commit small, commit often** — one logical change per commit, several per day.
- **Meaningful messages** — `feat:`, `fix:`, `test:`, `refactor:`, `docs:`, `perf:` + what & why.
- **Show iteration** — the wrong-then-right path is *good* (e.g., "tune weights v1 → v2 after ablation").
- **Never** one giant "initial commit" with the whole project.
- Commit the **eval numbers / ablation results** as you get them (proof of real measurement).

## 2. When to commit — cadence by layer/day

| Day | Suggested commits (one line each) |
|---|---|
| **1** | `chore: scaffold repo + uv env` · `feat: stream-ingest 100k candidates` · `feat: feature engineering v1` · `feat: honeypot/consistency flags` · `feat: naive scorer + CSV writer` · `test: validator passes on sample` |
| **2** | `feat: profile passages` · `feat: local CPU embeddings → V.npy` · `feat: BM25 index` · `feat: hybrid retrieve + RRF` · `feat: multi-signal Tier-A scorer` · `feat: behavioral multiplier + penalties` |
| **3** | `feat: NDCG/MAP/MRR harness` · `feat: synthetic anchors + rule-gold` · `feat: LLM-judge pseudo-labels (offline)` · `feat: honeypot-rate self-check` · `perf: tune weights v1→v2` · `feat: ablation table` |
| **4** | `feat: extractive reasoning generator` · `feat: nearest-evidence sentence` · `feat: Tier-B LambdaMART + TreeSHAP` · `docs: hero examples` · `feat: keyword baseline + lift chart` |
| **5** | `feat: Dockerfile + 1-command repro` · `fix: pin seeds for byte-exact CSV` · `docs: README + results` · `chore: submission_metadata.yaml` · `feat: sandbox space` · `docs: methodology deck` |
| **Jun 28** | `chore: final submission.csv (validated, honeypot=0)` |

## 3. Commit log (fill as you go)

| # | Date | Message | Layer |
|---|---|---|---|
| — | Jun 23 | _(first commit when repo scaffolds)_ | 0 |
|  |  |  |  |

## 4. Authenticity checklist (Stage-4)

- ☐ ≥ ~25–40 commits across ≥5 distinct days (not all on the last day)
- ☐ Messages describe *what & why*, not "update"
- ☐ At least a few commits show iteration/correction (v1→v2)
- ☐ Eval/ablation result commits present (proof of measurement)
- ☐ No single commit that dumps the whole codebase
- ☐ Repo reachable; organizer access can be granted at Stage 3

> **Tip:** commit the docs in `Documents/` too — they show the thinking evolved, which reinforces authenticity.
