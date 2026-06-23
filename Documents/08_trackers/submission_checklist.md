# 08 · Submission Checklist
### The final go / no-go list — run this before each of our (max 3) submissions

> No live leaderboard, only 3 submissions, last valid one counts. Don't submit until every box here is ✅.

---

## A. Format (Stage 1 — auto-reject if any fail)

- ☐ File is `<team_id>.csv`, **UTF-8**
- ☐ Header exactly: `candidate_id,rank,score,reasoning`
- ☐ **Exactly 100 data rows** (not 99, not 101)
- ☐ Ranks **1–100, each exactly once**
- ☐ Each `candidate_id` unique and **exists in `candidates.jsonl`** (`^CAND_[0-9]{7}$`)
- ☐ `score` **non-increasing** with rank; ties broken by candidate_id ascending
- ☐ `python validate_submission.py <team_id>.csv` prints **"Submission is valid."**

## B. Quality (Stage 2)

- ☐ Top-10 would make a real recruiter nod (manual eyeball)
- ☐ Local **NDCG@10 / NDCG@50 / MAP / P@10** recorded and acceptable
- ☐ No keyword-stuffer (non-tech title + crammed AI skills) in the top ~20
- ☐ ≥2 **hero candidates** (keyword filter would bury) ranked highly, with evidence

## C. DQ guards (Stage 3)

- ☐ **Honeypot rate in top 100 = 0** (self-check run)
- ☐ `rank.py` runs **<5 min**, **CPU only**, **no network**, **≤16 GB** from a fresh clone
- ☐ Precomputation documented (what's built offline vs at rank time)
- ☐ Repo reachable; README has the **single reproduce command**
- ☐ **Sandbox link** works on a ≤100-candidate sample

## D. Review readiness (Stages 4–5)

- ☐ 10 random reasonings pass: specific facts · JD connection · honest concern · no hallucination · variation · rank-consistency
- ☐ Git history shows real iteration (small, frequent, meaningful commits)
- ☐ `submission_metadata.yaml` filled (team, repo, sandbox, AI-tools, methodology)
- ☐ Methodology deck → PDF attached
- ☐ Every design choice explainable from memory (interview-ready)

## E. Personal (from `07/kartik_personal_goals.md`)

- ☐ I understand the whole pipeline end-to-end
- ☐ Submitting **Jun 28 morning** with buffer (not 11:59 PM)
- ☐ Frozen — no risky last-minute changes

---

> When A–D are all ✅ and honeypot rate is confirmed 0 → **submit.** Then update `expectation_tracker.md`.
