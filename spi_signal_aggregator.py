#!/usr/bin/env python3
"""Aggregate privacy-preserving Social Pain Intelligence (SPI) demand signals.

This tool counts demand signals only. It does NOT verify policy, prove prevalence,
or promote a signal into the Core 20 ground-truth dataset.
Uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

CATEGORIES = {
    "payment_fail": "Alipay/payment failure",
    "payment_pending": "Payment pending / duplicate-charge concern",
    "no_network": "No mobile data / connectivity",
    "didi_pickup": "DiDi pickup / driver meeting point",
    "luggage_capacity": "Vehicle / luggage capacity",
    "hotel_passport": "Hotel foreign-passport check-in",
    "rail_gate": "Railway gate / identity verification",
    "language_barrier": "Language / communication barrier",
    "readiness_unknown": "China travel readiness / preparation",
    "rehearsal_anxiety": "Independent-travel uncertainty / rehearsal",
}
ALLOWED_PLATFORMS = {
    "youtube", "reddit", "tiktok", "instagram", "xiaohongshu",
    "public_forum", "other_public_source",
}
REQUIRED = {"signal_id", "platform", "category", "abstract_pain", "observed_on"}
FORBIDDEN_RAW_FIELDS = {
    "raw_comment", "comment_text", "transcript", "username", "user_handle",
    "profile_url", "email", "phone", "account_id",
}


def load_records(path: Path) -> list[dict[str, Any]]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            return [dict(row) for row in csv.DictReader(f)]
    records = []
    with path.open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_no}: {exc}") from exc
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default="social_pain_signals.jsonl")
    parser.add_argument("--output", help="Optional path for a JSON summary report")
    args = parser.parse_args()

    path = Path(args.input)
    if not path.exists():
        print(f"No input file: {path}. Create it using SPI_SIGNAL_SCHEMA.md.")
        return 2

    records = load_records(path)
    counts: Counter[str] = Counter()
    platforms: Counter[str] = Counter()
    core_links: dict[str, set[str]] = defaultdict(set)
    seen_ids: set[str] = set()
    duplicate_ids: list[str] = []
    errors: list[str] = []
    warnings: list[str] = []
    fact_status: Counter[str] = Counter()

    for index, record in enumerate(records, 1):
        missing = sorted(REQUIRED - set(record))
        if missing:
            errors.append(f"row {index}: missing fields {', '.join(missing)}")
            continue

        forbidden = sorted(FORBIDDEN_RAW_FIELDS & set(record))
        if forbidden:
            errors.append(
                f"row {index} ({record.get('signal_id')}): raw/personal fields prohibited: "
                + ", ".join(forbidden)
            )

        sid = str(record["signal_id"]).strip()
        if not sid or sid in seen_ids:
            duplicate_ids.append(sid or f"<blank row {index}>")
        seen_ids.add(sid)

        platform = str(record["platform"]).strip().lower()
        category = str(record["category"]).strip().lower()
        if platform not in ALLOWED_PLATFORMS:
            errors.append(f"row {index} ({sid}): unsupported platform '{platform}'")
        if category not in CATEGORIES:
            errors.append(f"row {index} ({sid}): unknown category '{category}'")
            continue
        if not str(record["abstract_pain"]).strip():
            errors.append(f"row {index} ({sid}): abstract_pain is empty")
        if record.get("source_url") and not str(record["source_url"]).startswith("https://"):
            warnings.append(f"{sid}: source_url should be HTTPS or omitted")

        # Demand signal status is deliberately separate from fact/policy verification.
        demand_status = str(record.get("demand_status", "unreviewed")).strip()
        if demand_status not in {"unreviewed", "reviewed_public_signal", "excluded_noise"}:
            warnings.append(f"{sid}: unknown demand_status '{demand_status}'")
        status = str(record.get("fact_check_status", "not_checked")).strip()
        fact_status[status] += 1
        if status not in {"not_checked", "first_party_checked", "official_source_checked", "conflicting"}:
            warnings.append(f"{sid}: unknown fact_check_status '{status}'")

        counts[category] += 1
        platforms[platform] += 1
        core_id = str(record.get("candidate_core_id", "")).strip()
        if core_id:
            core_links[category].add(core_id)

    if duplicate_ids:
        errors.append("duplicate signal_id values: " + ", ".join(sorted(set(duplicate_ids))))

    report = {
        "report_type": "spi_demand_signal_aggregation",
        "input_file": str(path),
        "signal_count": len(records),
        "category_counts": {key: counts.get(key, 0) for key in CATEGORIES},
        "platform_counts": dict(sorted(platforms.items())),
        "candidate_core_links": {key: sorted(value) for key, value in sorted(core_links.items())},
        "fact_check_status_counts": dict(sorted(fact_status.items())),
        "validation_errors": errors,
        "warnings": warnings,
        "interpretation": (
            "Counts describe only the manually collected sample. They are not population "
            "prevalence, policy evidence, or proof that a claim is true. Social content is "
            "a demand signal only. Never promote a signal into Core 20 without independent "
            "fact verification and human review."
        ),
    }

    print("=== GoChinaTrip Social Pain Intelligence — demand signal report ===")
    print(f"Signals read: {len(records)}")
    for key, label in CATEGORIES.items():
        print(f"- {label} ({key}): {counts.get(key, 0)}")
    print("\nPlatform counts:", dict(platforms))
    print("Fact-check status (separate from demand frequency):", dict(fact_status))
    print(f"Validation errors: {len(errors)}")
    for error in errors:
        print("  ERROR:", error)
    for warning in warnings:
        print("  WARNING:", warning)
    print("\nIMPORTANT: demand frequency is not policy evidence or population prevalence.")

    if args.output:
        Path(args.output).write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"Summary written to {args.output}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
