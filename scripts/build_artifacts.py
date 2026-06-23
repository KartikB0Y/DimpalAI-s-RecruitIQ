#!/usr/bin/env python3
"""OFFLINE artifact builder (slow OK — may exceed the 5-minute window).

Reads candidates.jsonl and produces the precomputed artifacts that rank.py consumes:
    artifacts/features.parquet   engineered features per candidate
    artifacts/V.npy              candidate embeddings (100k x 384, float16)
    artifacts/bm25.pkl           sparse index
    artifacts/role_spec.json     parsed JD + weights
    artifacts/q.npy              the (single, fixed) JD query embedding

Allowed to use the local embedding model here. NOTHING here runs at rank time.
"""

import argparse


def main() -> None:
    ap = argparse.ArgumentParser(description="Build offline artifacts for the ranker.")
    ap.add_argument("--candidates", required=True, help="path to candidates.jsonl")
    ap.add_argument("--config", default="config/config.yaml")
    ap.add_argument("--artifacts", default="artifacts")
    args = ap.parse_args()

    # TODO(day1-2): ingest -> features (+honeypot flags) -> passages
    # TODO(day2): local embeddings -> V.npy ; bm25 index ; role_spec + q.npy
    raise SystemExit("build_artifacts.py: not implemented yet (scaffold).")


if __name__ == "__main__":
    main()
