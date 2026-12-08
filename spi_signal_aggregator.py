#!/usr/bin/env python3
"""Aggregate and validate privacy-safe SPI demand signals.

Counts only the manually collected sample. It does not verify claims, estimate
population prevalence, or promote records into the Core 20 ground-truth file.
Python standard library only.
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
    "payment_fail": "Payment failure",
    "payment_pending": "Payment pending / duplicate-charge concern",
    "no_network": "Connectivity / no network",
    "didi_pickup": "DiDi pickup / driver meeting point",
    "luggage_capacity": "Vehicle / luggage capacity",
    "hotel_passport": "Hotel foreign-passport check-in",
    "rail_gate": "Railway gate / identity verification",
    "language_barrier": "Language / communication barrier",
    "readiness_unknown": "China travel readiness / preparation",
    "rehearsal_anxiety": "Independent-travel uncertainty / rehearsal",
}
STRATA = {
    "payments": {"categories": ["payment_fail", "payment_pending"], "target_signals": 18},
    "connectivity": {"categories": ["no_network"], "target_signals": 15},
    "transport": {"categories": ["didi_pickup", "luggage_capacity"], "target_signals": 18},
    "hotel": {"categories": ["hotel_passport"], "target_signals": 15},
    "rail": {"categories": ["rail_gate"], "target_signals": 15},
    "communication_and_readiness": {
        "categories": ["language_barrier", "readiness_unknown", "rehearsal_anxiety"],
        "target_signals": 19,
    },
}
ALLOWED_PLATFORMS = {
    "youtube", "reddit", "tiktok", "instagram", "xiaohongshu",
    "public_forum", "other_public_source",
}
DEMAND_STATUSES = {"unreviewed", "reviewed_public_signal", "excluded_noise"}
FACT_STATUSES = {"not_checked", "first_party_checked", "official_source_checked", "conflicting"}
EXECUTION_GAPS = {
    "next_step_unclear", "safety_uncertainty", "verification_unclear",
    "communication_block", "fallback_missing", "stop_condition_unclear",
    "concept_only_no_field_action", "not_applicable", "not_assessed",
}
REQUIRED = {"signal_id", "platform", "category", "abstract_pain", "observed_on"}
FORBIDDEN_RAW_FIELDS = {
    "raw_comment", "comment_text", "transcript", "username", "user_handle",
    "profile_url", "email", "phone", "account_id", "raw_video_caption",
}
DEFAULT_REVIEW_TTL_DAYS = {
    "payment_fail": 90, "payment_pending": 90, "hotel_passport": 90,
    "rail_gate": 90, "didi_pickup": 90, "luggage_capacity": 90,
    "no_network": 180, "language_barrier": 365,
    "readiness_unknown": 180, "rehearsal_anxiety": 180,
}


def load_records(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".csv":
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


def stratum_for(category: str) -> str | None:
    for name, config in STRATA.items():
        if category in config["categories"]:
            return name
    return None


def aggregate(records: list[dict[str, Any]], input_file: str = "<memory>") -> dict[str, Any]:
    category_counts: Counter[str] = Counter()
    platform_counts: Counter[str] = Counter()
    status_counts: Counter[str] = Counter()
    gap_counts: Counter[str] = Counter()
    thread_sets: dict[str, set[str]] = defaultdict(set)
    stratum_signals: Counter[str] = Counter()
    stratum_threads: dict[str, set[str]] = defaultdict(set)
    core_links: dict[str, set[str]] = defaultdict(set)
    seen_ids: set[str] = set()
    errors: list[str] = []
    warnings: list[str] = []

    for index, row in enumerate(records, 1):
        missing = sorted(REQUIRED - set(row))
        if missing:
            errors.append(f"row {index}: missing fields {', '.join(missing)}")
            continue
        sid = str(row["signal_id"]).strip()
        if not sid or sid in seen_ids:
            errors.append(f"row {index}: blank or duplicate signal_id '{sid}'")
        seen_ids.add(sid)

        forbidden = sorted(FORBIDDEN_RAW_FIELDS & set(row))
        if forbidden:
            errors.append(f"{sid}: prohibited raw/personal fields: {', '.join(forbidden)}")

        platform = str(row["platform"]).strip().lower()
        category = str(row["category"]).strip().lower()
        if platform not in ALLOWED_PLATFORMS:
            errors.append(f"{sid}: unsupported platform '{platform}'")
        if category not in CATEGORIES:
            errors.append(f"{sid}: unknown category '{category}'")
            continue
        if not str(row["abstract_pain"]).strip():
            errors.append(f"{sid}: abstract_pain is empty")

        demand_status = str(row.get("demand_status", "unreviewed")).strip()
        fact_status = str(row.get("fact_check_status", "not_checked")).strip()
        if demand_status not in DEMAND_STATUSES:
            errors.append(f"{sid}: invalid demand_status '{demand_status}'")
        if fact_status not in FACT_STATUSES:
            errors.append(f"{sid}: invalid fact_check_status '{fact_status}'")
        status_counts[f"{demand_status}|{fact_status}"] += 1

        gap = str(row.get("execution_gap", "not_assessed")).strip()
        if gap not in EXECUTION_GAPS:
            errors.append(f"{sid}: invalid execution_gap '{gap}'")
        else:
            gap_counts[gap] += 1

        source_key = str(row.get("source_thread_id") or row.get("source_url") or "").strip()
        if not source_key:
            warnings.append(f"{sid}: no source_thread_id/source_url; cannot count a distinct discussion")
        else:
            thread_sets[platform].add(source_key)

        category_counts[category] += 1
        platform_counts[platform] += 1
        stratum = stratum_for(category)
        if stratum:
            stratum_signals[stratum] += 1
            if source_key:
                stratum_threads[stratum].add(source_key)

        core_id = str(row.get("candidate_core_id", "")).strip()
        if core_id:
            core_links[category].add(core_id)

        ttl = row.get("review_ttl_days")
        if fact_status in {"first_party_checked", "official_source_checked"}:
            if not ttl:
                warnings.append(f"{sid}: checked claim has no review_ttl_days")
            if not row.get("reviewed_at"):
                warnings.append(f"{sid}: checked claim has no reviewed_at")
            if not row.get("applicability_scope"):
                warnings.append(f"{sid}: checked claim has no applicability_scope")
        if ttl not in (None, ""):
            try:
                if int(ttl) <= 0:
                    errors.append(f"{sid}: review_ttl_days must be positive")
            except (TypeError, ValueError):
                errors.append(f"{sid}: review_ttl_days must be an integer")

    strata_report = {}
    for name, config in STRATA.items():
        count = stratum_signals[name]
        target = config["target_signals"]
        strata_report[name] = {
            "categories": config["categories"],
            "target_signal_records": target,
            "observed_signal_records": count,
            "remaining_signal_records": max(0, target - count),
            "distinct_discussion_threads_in_sample": len(stratum_threads[name]),
            "target_status": "target_met" if count >= target else "in_progress",
        }

    total_threads = set().union(*thread_sets.values()) if thread_sets else set()
    return {
        "report_type": "spi_stratified_demand_signal_report",
        "input_file": input_file,
        "signal_records": len(records),
        "distinct_discussion_threads_in_sample": len(total_threads),
        "distinct_discussion_threads_by_platform": {
            platform: len(threads) for platform, threads in sorted(thread_sets.items())
        },
        "category_signal_counts": {key: category_counts.get(key, 0) for key in CATEGORIES},
        "platform_signal_counts": dict(sorted(platform_counts.items())),
        "stratified_sampling": strata_report,
        "execution_gap_counts": dict(sorted(gap_counts.items())),
        "demand_and_fact_status_counts": dict(sorted(status_counts.items())),
        "candidate_core_links": {
            key: sorted(value) for key, value in sorted(core_links.items())
        },
        "validation_errors": errors,
        "warnings": warnings,
        "interpretation": (
            "All counts describe only this manually collected sample. Signal records are not "
            "unique people; distinct discussion threads are not necessarily distinct people. "
            "Quota targets are exploratory coverage controls, not statistical representativeness. "
            "Social posts are demand signals, never policy evidence. Promotion into Core 20 "
            "requires independent fact verification and human review."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default="social_pain_signals.jsonl")
    parser.add_argument("--output", help="Optional JSON report path")
    parser.add_argument("--self-test", action="store_true", help="Run built-in synthetic tests")
    args = parser.parse_args()

    if args.self_test:
        sample = [
            {"signal_id": "T1", "platform": "reddit", "category": "luggage_capacity",
             "abstract_pain": "Abstract test scenario", "observed_on": "2026-12-08",
             "source_url": "https://example.org/thread/1", "demand_status": "reviewed_public_signal",
             "fact_check_status": "not_checked", "execution_gap": "fallback_missing"},
            {"signal_id": "T2", "platform": "reddit", "category": "luggage_capacity",
             "abstract_pain": "Second scenario from same thread", "observed_on": "2026-12-08",
             "source_url": "https://example.org/thread/1", "demand_status": "reviewed_public_signal",
             "fact_check_status": "not_checked", "execution_gap": "not_assessed"},
        ]
        test_report = aggregate(sample)
        assert test_report["signal_records"] == 2
        assert test_report["distinct_discussion_threads_in_sample"] == 1
        assert test_report["stratified_sampling"]["transport"]["observed_signal_records"] == 2
        assert not test_report["validation_errors"]
        print("SPI self-test: PASS (2 records, 1 distinct discussion thread, transport stratum counted)")
        return 0

    path = Path(args.input)
    if not path.exists():
        print(f"No input file: {path}. Create it using SPI_SIGNAL_SCHEMA.md.")
        return 2
    report = aggregate(load_records(path), str(path))
    print("=== GoChinaTrip SPI — stratified demand signal report ===")
    print(f"Signal records: {report['signal_records']}")
    print(f"Distinct discussion threads in sample: {report['distinct_discussion_threads_in_sample']}")
    for name, values in report["stratified_sampling"].items():
        print(f"- {name}: {values['observed_signal_records']}/{values['target_signal_records']} "
              f"records; {values['distinct_discussion_threads_in_sample']} distinct threads")
    print("Execution gaps:", report["execution_gap_counts"])
    print(f"Validation errors: {len(report['validation_errors'])}")
    for error in report["validation_errors"]:
        print("ERROR:", error)
    for warning in report["warnings"]:
        print("WARNING:", warning)
    print("\nNOTE: sample counts are not population prevalence or policy evidence.")
    if args.output:
        Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                     encoding="utf-8")
        print(f"Report written to {args.output}")
    return 1 if report["validation_errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
