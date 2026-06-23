# 01 · Vision
### DimpalAI Recruit IQ — what we're building and why

> One job. One hundred thousand people. The right hundred, in order, with a reason for each.

---

## The problem (in one breath)

Recruiters go through hundreds of profiles and still miss the right person — not because the talent isn't there, but because **keyword filters can't see what actually matters.** You type a title, you get a list, and half the time the best person never shows up because their profile didn't use the exact words the filter wanted.

## What we're building

> **An explainable ranking engine that reads one job description, looks at 100,000 candidates, and returns the 100 best-fit people — ranked best-first, each with a short, honest reason.**

It ranks by **fit and meaning**, not string-matching. It catches the great candidate who described their work in plain words, and it refuses to be fooled by the fake who stuffed every buzzword into their skills list.

### The analogy that makes it click
It's an exam where the question paper has 100,000 entries and only a few hundred are genuine fits — the rest are decoys and traps on purpose. The skill being tested is: **can you find the few right answers hidden in a sea of wrong ones, without getting fooled?**

---

## Challenge identity

| Field | Value |
|---|---|
| Event | **India Runs** — nationwide AI hackathon (Tech Drop AI + HackerEarth) |
| Track | **Track 1 — Intelligent Candidate Discovery** (the Data & AI Challenge) |
| Problem owner | **Redrob (Red Rob AI)** — a real hiring problem they're working on |
| Our product name | **DimpalAI Recruit IQ** |
| The job we rank for | **Senior AI Engineer, founding team @ Redrob** (Pune/Noida, 5–9 yrs) |
| Pool size | **100,000 candidates** → rank the **top 100** |

---

## How it works (the flow)

```
   The Job (1 JD)  ──┐
                     ├──►  UNDERSTAND the role (what it truly needs)
   The Data (100k) ──┘            │
                                  ▼
                    SCORE every candidate on real signals
                    (verified skills · career history · level · behavior)
                                  ▼
                    REMOVE the traps (honeypots, keyword-stuffers, ghosts)
                                  ▼
                    SORT  →  take top 100  →  write a reason for each
                                  ▼
                         submission.csv  (our answer)
```

**Important:** because of the contest rules, the "AI" here is **our own offline scoring program** (fast math + rules + pre-computed meaning vectors) — *not* a live ChatGPT/Claude call per candidate. The intelligence is baked into the scoring logic, computed once and run offline in under 5 minutes. (See `03_architecture`.)

---

## What we must deliver

1. **A GitHub repo** — clean, complete, working code that reproduces the ranking with one command.
2. **A methodology deck → PDF** — what we built, why, and how.
3. **The ranked output file** — `submission.csv`, top 100, exact format.

## Key dates

| Date (2026) | Milestone |
|---|---|
| ~~June 8~~ | Registrations closed (done) |
| **June 28** | **Submission deadline ← our target** |
| July 2–3 | Evaluation |
| July 16 | Grand finale (virtual) |
| July 22 | Results announced |

> **Today is June 23, 2026 — ~5 days of build time left.**

---

## Success, in one sentence

> A recruiter would nod at our top 10, our system surfaces ≥2 great fits a keyword filter would bury, zero honeypots reach the top, every pick has an honest grounded reason, and the whole thing runs offline on a laptop in under 5 minutes.

➡ Next: **`02_research`** — what the data actually contains and how each field becomes a signal.
