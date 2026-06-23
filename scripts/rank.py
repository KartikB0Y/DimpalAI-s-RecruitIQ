#!/usr/bin/env python3
"""ONLINE ranker — walking skeleton (Day 1).

Reads candidates.jsonl and writes the top-100 submission CSV.
CPU-only, no network, stdlib-only (no installs needed to run this version).

This is the lexical/feature-based Tier-0 baseline. The embedding-based cascade
(build_artifacts.py -> dense retrieval) layers on top in Day 2 without changing
the scoring contract. Constants below move to config/config.yaml once we wire pyyaml.

Usage:
    python scripts/rank.py --candidates <path>/candidates.jsonl --out submission.csv
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re

TODAY = dt.date(2026, 6, 23)

# ── Domain vocab (the JD, decoded) ────────────────────────────────────────────
STRONG_TITLES = (
    "ai engineer", "ml engineer", "machine learning engineer", "applied ml",
    "ai specialist", "data scientist", "nlp engineer", "ai research", "ml ",
    "lead ai", "staff ml", "principal ml",
)
TECH_TITLES = (  # potential hidden gems — read their work, not their title
    "software engineer", "full stack", "fullstack", "backend", "back-end",
    "data engineer", "cloud engineer", "devops", "java developer", ".net",
    "frontend", "front-end", "mobile developer", "platform engineer",
)
NONTECH_TITLES = (
    "hr manager", "human resources", "accountant", "sales", "content writer",
    "marketing", "civil engineer", "mechanical engineer", "graphic designer",
    "customer support", "operations manager", "business analyst", "project manager",
)
MUST_HAVE_SKILLS = (
    "retrieval", "embedding", "ranking", "vector", "search", "recommendation",
    "recsys", "nlp", "natural language", "machine learning", "deep learning",
    "information retrieval", "python", "semantic", "llm", "transformer",
    "learning to rank", "elasticsearch", "faiss", "bm25",
)
EVIDENCE = (
    "recommendation system", "ranking system", "search system", "retrieval",
    "embedding", "recsys", "information retrieval", "personalization",
    "semantic search", "vector search", "learning to rank", "relevance",
    "a/b test", "ndcg", "shipped", "production", "at scale", "real users",
)
DOMAIN_TERMS = ("nlp", "natural language", "information retrieval", "search",
                "retrieval", "ranking", "recommendation", "embedding")
CONSULTING = ("tcs", "infosys", "wipro", "accenture", "cognizant", "capgemini",
              "tech mahindra", "mindtree", "ltimindtree", "hcl")
INDIA_METROS = ("noida", "pune", "hyderabad", "bangalore", "bengaluru", "mumbai",
                "delhi", "gurgaon", "gurugram", "chennai")

WEIGHTS = {  # mirrors config/config.yaml
    "career_semantic_fit": 0.32, "verified_skill_match": 0.22, "seniority_fit": 0.14,
    "domain_match": 0.12, "location_logistics": 0.12, "engineering_proof": 0.08,
}


def _days_since(date_str: str | None) -> float:
    if not date_str:
        return 9999.0
    try:
        return float((TODAY - dt.date.fromisoformat(date_str[:10])).days)
    except ValueError:
        return 9999.0


def _clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


# ── Feature functions ─────────────────────────────────────────────────────────

def honeypot_flags(c: dict) -> list[str]:
    flags = []
    skills = c.get("skills") or []
    n_unbacked_expert = sum(
        1 for s in skills
        if (s.get("proficiency") in ("advanced", "expert"))
        and (s.get("duration_months", 0) or 0) == 0
    )
    if n_unbacked_expert >= 3:
        flags.append("expert_zero_duration")
    yrs = c.get("profile", {}).get("years_of_experience", 0) or 0
    career_yrs = sum((h.get("duration_months", 0) or 0) for h in (c.get("career_history") or [])) / 12.0
    if yrs - career_yrs > 4.0 and yrs > 6:
        flags.append("exp_exceeds_career")
    return flags


def title_relevance(title: str, hist: list[dict]) -> float:
    titles = [title] + [(h.get("title") or "").lower() for h in hist]
    blob = " ".join(titles)
    if any(t in blob for t in STRONG_TITLES):
        return 1.0
    if any(t in blob for t in TECH_TITLES):
        return 0.55
    if any(t in title for t in NONTECH_TITLES):
        return 0.0
    return 0.3


def evidence_score(summary: str, hist: list[dict]) -> float:
    blob = summary + " " + " ".join((h.get("description") or "").lower() for h in hist)
    hits = sum(1 for e in EVIDENCE if e in blob)
    return _clamp(hits / 5.0)


def skill_score(skills: list[dict], assess: dict) -> float:
    backed = 0
    seen = set()
    for s in skills:
        name = (s.get("name") or "").lower()
        if not any(m in name for m in MUST_HAVE_SKILLS) or name in seen:
            continue
        seen.add(name)
        dur = s.get("duration_months", 0) or 0
        end = s.get("endorsements", 0) or 0
        a = assess.get(s.get("name", ""), None)
        is_backed = dur > 0 and (end > 0 or (a is not None and a >= 50))
        backed += 1.0 if is_backed else 0.25  # unbacked AI skills count little (anti-stuffer)
    return _clamp(backed / 4.0)


def seniority_fit(yrs: float) -> float:
    if 6 <= yrs <= 8:
        return 1.0
    if 5 <= yrs <= 9:
        return 0.8
    if 4 <= yrs < 5 or 9 < yrs <= 11:
        return 0.5
    return 0.2


def domain_score(skills: list[dict], summary: str, hist: list[dict]) -> float:
    blob = summary + " " + " ".join((s.get("name") or "").lower() for s in skills)
    blob += " " + " ".join((h.get("description") or "").lower() for h in hist)
    hits = sum(1 for d in DOMAIN_TERMS if d in blob)
    return _clamp(hits / 4.0)


def eng_proof(sig: dict) -> float:
    gh = sig.get("github_activity_score", -1)
    return _clamp((gh / 100.0) if gh and gh > 0 else 0.0)


def location_score(p: dict, sig: dict) -> float:
    country = (p.get("country") or "").lower()
    loc = (p.get("location") or "").lower()
    relocate = bool(sig.get("willing_to_relocate"))
    if country == "india":
        return 1.0 if any(m in loc for m in INDIA_METROS) else (0.8 if relocate else 0.6)
    return 0.25 if relocate else 0.0


def availability(sig: dict) -> float:
    a = 0.40
    recency = _days_since(sig.get("last_active_date"))
    a += 0.25 * _clamp(1.0 - recency / 120.0)            # logged in recently?
    a += 0.15 if sig.get("open_to_work_flag") else 0.0
    a += 0.20 * _clamp(sig.get("recruiter_response_rate", 0.0) or 0.0)
    return _clamp(a, 0.40, 1.0)


def penalties(c: dict, p: dict, sig: dict, title: str, hist: list[dict]) -> float:
    pen = 0.0
    if any(t in title for t in NONTECH_TITLES):
        pen += 0.30
    companies = [(h.get("company") or "").lower() for h in hist]
    if companies and all(any(x in co for x in CONSULTING) for co in companies):
        pen += 0.25
    if "research" in title and evidence_score("", hist) < 0.2:
        pen += 0.20
    if (p.get("country") or "").lower() != "india" and not sig.get("willing_to_relocate"):
        pen += 0.30
    durs = [(h.get("duration_months", 0) or 0) for h in hist]
    if len(durs) >= 3 and (sum(durs) / len(durs)) < 18:
        pen += 0.15
    return pen


# ── Scoring + reasoning ───────────────────────────────────────────────────────

def score_candidate(c: dict) -> tuple[float, dict, list[str]]:
    p = c.get("profile", {}) or {}
    sig = c.get("redrob_signals", {}) or {}
    hist = c.get("career_history", []) or []
    skills = c.get("skills", []) or []
    title = (p.get("current_title") or "").lower()
    summary = (p.get("summary") or "").lower()
    yrs = float(p.get("years_of_experience", 0) or 0)
    assess = sig.get("skill_assessment_scores", {}) or {}

    tr = title_relevance(title, hist)
    sub = {
        "career_semantic_fit": _clamp(0.6 * evidence_score(summary, hist) + 0.4 * tr),
        "verified_skill_match": skill_score(skills, assess),
        "seniority_fit": seniority_fit(yrs),
        "domain_match": domain_score(skills, summary, hist),
        "location_logistics": location_score(p, sig),
        "engineering_proof": eng_proof(sig),
    }
    raw = sum(WEIGHTS[k] * v for k, v in sub.items())
    avail = availability(sig)
    pen = penalties(c, p, sig, title, hist)
    flags = honeypot_flags(c)

    fit = _clamp(raw * avail - pen)
    if flags:
        fit = min(fit, 0.0005)  # honeypots forced to the bottom (DQ guard)
    return fit, sub, flags


def reason(c: dict, sub: dict, fit: float, rank_hint: float) -> str:
    p = c.get("profile", {}) or {}
    sig = c.get("redrob_signals", {}) or {}
    title = p.get("current_title") or "Candidate"
    yrs = float(p.get("years_of_experience", 0) or 0)
    parts = [f"{title}, {yrs:.1f} yrs"]

    if sub["career_semantic_fit"] >= 0.6:
        parts.append("career history shows relevant retrieval/ranking work")
    if sub["verified_skill_match"] >= 0.5:
        parts.append("verified must-have skills")
    elif sub["verified_skill_match"] > 0:
        parts.append("partial, mostly unverified skill match")
    if availability(sig) >= 0.8:
        parts.append("active and responsive")

    concerns = []
    if sub["location_logistics"] < 0.6:
        concerns.append("outside preferred India metros")
    np_ = sig.get("notice_period_days")
    if np_ and np_ > 30:
        concerns.append(f"{np_}-day notice")
    if _days_since(sig.get("last_active_date")) > 120:
        concerns.append("inactive recently")

    if rank_hint < 0.35 and not any(s in " ".join(parts) for s in ("relevant", "verified")):
        head = "Adjacent fit only — included near the cutoff: " + "; ".join(parts)
    else:
        head = "; ".join(parts)
    if concerns:
        head += ". Concern: " + ", ".join(concerns[:2])
    return head[:240]


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    ap = argparse.ArgumentParser(description="Rank top-100 candidates → submission CSV.")
    ap.add_argument("--candidates", required=True)
    ap.add_argument("--out", default="submission.csv")
    ap.add_argument("--top", type=int, default=100)
    args = ap.parse_args()

    scored: list[tuple[float, str, dict, dict]] = []
    n = 0
    with open(args.candidates, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            c = json.loads(line)
            n += 1
            fit, sub, _flags = score_candidate(c)
            scored.append((round(fit, 4), c["candidate_id"], sub, c))

    # sort: score desc, then candidate_id asc (satisfies the validator's tie-break rule)
    scored.sort(key=lambda r: (-r[0], r[1]))
    top = scored[: args.top]

    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["candidate_id", "rank", "score", "reasoning"])
        for i, (sc, cid, sub, c) in enumerate(top, start=1):
            w.writerow([cid, i, f"{sc:.4f}", reason(c, sub, sc, sc)])

    print(f"Ranked {n} candidates -> wrote top {len(top)} to {args.out}")


if __name__ == "__main__":
    main()
