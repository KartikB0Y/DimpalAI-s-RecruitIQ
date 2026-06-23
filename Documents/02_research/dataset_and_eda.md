# 02 · Research — Dataset, EDA & Signal Map
### What the real data contains, and how every field becomes a ranking signal

> Felix's strongest tip: *"Spend time with the dataset before you build — the signals in the data will tell you more than any architecture decision."* This is that work. Every number here came from a full pass over all **100,000** records.

---

## 1. The bundle

Location: `dataset/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/`

| File | What it is |
|---|---|
| `candidates.jsonl` | **100,000 candidate profiles** (487 MB), one JSON per line — the pool we rank |
| `candidate_schema.json` | JSON-Schema for every field |
| `job_description.docx` | The ONE job: **Senior AI Engineer @ Redrob** (decoded in `job_description_decoded.md`) |
| `redrob_signals_doc.docx` | Reference for the 23 behavioral signals |
| `submission_spec.docx` | The rulebook (format, compute limits, scoring, 5 eval stages) |
| `validate_submission.py` | Format validator — run before every upload |
| `sample_submission.csv` | Format example — **deliberately a BAD ranking** (ranks traps at the top) |
| `sample_candidates.json` | First 50 candidates, pretty-printed |

---

## 2. The candidate record (schema)

```
candidate_id            "CAND_0000001"   (regex ^CAND_[0-9]{7}$)
profile {
    anonymized_name, headline, summary,           ← summary = multi-sentence, plain language
    location, country, years_of_experience (0–50),
    current_title, current_company, current_company_size, current_industry
}
career_history [ 1–10 jobs {
    company, title, start_date, end_date, duration_months, is_current,
    industry, company_size,
    description           ← role achievements in PLAIN LANGUAGE (the most important field)
} ]
education [ 0–5 { institution, degree, field_of_study, start_year, end_year, grade,
                  tier (tier_1..tier_4 | unknown) } ]
skills [ 0+ { name, proficiency (beginner|intermediate|advanced|expert),
              endorsements, duration_months } ]      ← duration = months actually used
certifications [ {name, issuer, year} ]
languages [ {language, proficiency} ]
redrob_signals { 23 behavioral signals — see §4 }
```

> **The single most important field:** `career_history[].description`. The best candidates ("plain-language Tier-5s") describe building ranking/search/recsys systems *in plain words* without the buzzwords. Read only `skills` + `current_title` and you miss them. Read the descriptions and you catch them.

---

## 3. EDA — the landscape (full 100K pass)

**Experience:** median **6.8 yrs**, range 1.0–16.9. The JD's 5–9 band covers a huge slice → experience is a *filter*, not a *ranker*.

**Geography:** **75.1% India** (75,113), 10% USA, the rest thin across Australia/Canada/UK/Germany/Singapore/UAE. Indian candidates spread evenly across metros (~4,000–4,300 each): Bhubaneswar, **Noida (4,283)**, Hyderabad (4,283), Jaipur, Bangalore, Kolkata, Indore, **Pune (4,186)**, Chennai, Delhi… → **non-India ≈ effectively out** (no visa sponsorship per JD).

**Behavioral reality:**
- **54.9% are STALE** (last active before ~2026-02-22, ≈4 months ago) → availability is a *major* discriminator.
- 35.3% `open_to_work` · 35.4% have GitHub linked · 28.8% willing to relocate.

**The title pool is mostly irrelevant BY DESIGN.** Top current titles (each ~5,500–5,800): Business Analyst, **HR Manager**, Mechanical Engineer, Accountant, Project Manager, Customer Support, Operations Manager, **Content Writer**, Sales Executive, Civil Engineer, Graphic Designer, **Marketing Manager**. Software-ish titles are smaller: Software Engineer (3,450), Full Stack (2,873), Cloud (2,836), Java (2,809), .NET (2,788), DevOps (2,787), Mobile (2,757), Frontend (2,738).

**Genuinely AI/ML-titled candidates: only ~852 (775 India)** — and many are themselves dealbreakers:

| Title | Count | Note |
|---|---|---|
| ML Engineer | 167 | strong |
| **AI Research Engineer** | 153 | *research = JD dealbreaker* |
| Data Scientist | 145 | depends on production signal |
| **Junior ML Engineer** | 131 | *below the 5–9 band* |
| AI Specialist | 130 | vague — verify |
| Machine Learning Engineer | 24 | strong |
| Applied ML Engineer | 23 | strong (applied + product) |
| AI Engineer | 21 | strong |
| Senior Data Scientist | 19 | strong |
| NLP Engineer | 14 | on-thesis (NLP/IR) |
| Senior NLP / Senior ML / Staff ML | 6 each | strong |
| **Senior AI Engineer** | 4 | exact-title match |
| Lead AI Engineer | 3 | strong |

→ True fits are **rare**, exactly as the JD says: *"we'd rather see 10 great matches than 1000 maybes."* The real top picks include **plain-language Tier-5s hiding in the Software Engineer / Full Stack / Data Scientist buckets** — found only by reading career descriptions.

---

## 4. The 23 behavioral signals (`redrob_signals`)

| Group | Signals | How we use it |
|---|---|---|
| **Availability** | `open_to_work_flag`, `last_active_date`, `notice_period_days`, `willing_to_relocate`, `preferred_work_mode` | Gate/multiplier. Stale + not-open = down-weight. JD wants <30d notice, Pune/Noida. |
| **Responsiveness** | `recruiter_response_rate`, `avg_response_time_hours`, `interview_completion_rate`, `offer_acceptance_rate` | A profile you can't reach ≈ unhireable. Down-weight low response. |
| **Skill verification** | `skill_assessment_scores` (per-skill 0–100) | **Anti-stuffer weapon.** Cross-check claimed proficiency vs measured score. "Expert" + assessment 38 = inflated. |
| **Demand proxy** | `profile_views_received_30d`, `search_appearance_30d`, `saved_by_recruiters_30d` | Mild positive — the market already rates them. |
| **Engagement / proof** | `github_activity_score` (-1 if none), `connection_count`, `endorsements_received`, `applications_submitted_30d`, `profile_completeness_score` | Supporting evidence; GitHub matters for an eng role. |
| **Logistics** | `expected_salary_range_inr_lpa`, `verified_email`, `verified_phone`, `linkedin_connected`, `signup_date` | Minor trust/contactability. |

---

## 5. The four traps (the whole game)

1. **Keyword-stuffers** — non-tech title (HR/Marketing/Content/Sales) with AI skills crammed into `skills`. Perfect to keyword/embedding match; not an AI engineer. *Counter:* require career history + assessment scores to back the claims.
2. **Plain-language Tier-5s** — genuine fits whose `summary`/`description` describe building recsys/search/ranking at a product company but never use buzzwords. *Counter:* embeddings over the description text, not keyword presence.
3. **Behavioral twins** — ~identical on paper; behavioral signals (active vs ghost) decide. *Counter:* the behavioral multiplier (§4).
4. **Honeypots (~80)** — subtly impossible profiles (*"expert" in 10 skills with 0 months used*; *8 yrs tenure at a 3-yr-old company*). **Forced to relevance tier 0.** **>10% of your top-100 being honeypots = disqualification (Stage 3).** *Counter:* consistency checks (§7).

> The provided `sample_submission.csv` ranks an "HR Manager with 9 AI core skills" at **rank 1** — that's trap #1, on purpose. It's a what-NOT-to-do reference.

---

## 6. Signal map (field → how it scores) — the spec for the ranker

| Source field(s) | Derived signal | Direction | Notes |
|---|---|---|---|
| `career_history[].description` + `summary` (embedded) | **Semantic fit to role** | ⬆⬆ strongest | The plain-language Tier-5 detector. |
| `career_history[].company`/`industry`/`company_size` | Product vs services/consulting | ⬆/⬇ | Consulting-only = penalty; product co = boost. |
| `skills[]` + `skill_assessment_scores` | **Verified skill match** | ⬆ | Claim must be backed by duration/endorsements/assessment. |
| `current_title` + history titles | Title relevance + trajectory | ⬆/⬇ | Non-tech title = penalty; hop every ~1.5yr = penalty. |
| `years_of_experience` + durations | Seniority/level fit (5–9, ideal 6–8) | ⬆ band | Filter, not ranker. |
| `field_of_study` / `education.tier` | Domain relevance | ⬆ small | Use field for NLP/CS; **`tier` cautiously** — JD is anti-pedigree. |
| `location`/`country`/`willing_to_relocate` | Geography fit | gate | India + metro or relocate; non-India near-exclude. |
| behavioral availability/responsiveness | **Availability multiplier** | ×0.x–×1.0 | Stale/unreachable/long-notice shrink score. |
| `github_activity_score`, OSS/certs | Engineering-proof boost | ⬆ small | JD values OSS/external validation. |
| consistency checks | **Honeypot flag** | exclude | DQ risk if in top 100. |

---

## 7. Honeypot detection (DQ-critical)

Rules to implement (cheap, CPU):
- `proficiency == "expert"` AND `duration_months == 0`, especially across **multiple** skills *(single-skill version flags 21 distinct candidates; real ~80 cluster on multi-skill + tenure impossibilities)*.
- `years_of_experience` ≫ Σ `career_history[].duration_months` (claims more than the timeline supports).
- A role's tenure exceeding the plausible age of its company.
- "Expert" with `endorsements == 0` and no/low assessment score.

We **don't special-case** honeypots in ranking (a good system avoids them naturally) — we add a consistency penalty so none reach the top 100, and we **log the honeypot rate as a self-check before submitting.**

➡ See `job_description_decoded.md` for the JD turned into must-haves/dealbreakers/weights.
