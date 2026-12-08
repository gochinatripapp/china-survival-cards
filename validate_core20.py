#!/usr/bin/env python3
"""Zero-dependency structural and integrity checks for the GoChinaTrip Core 20 JSONL."""
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

DATA = Path(sys.argv[1] if len(sys.argv) > 1 else "china_travel_cognition_ground_truth.jsonl")
MANIFEST = Path(sys.argv[2] if len(sys.argv) > 2 else "integrity-manifest.json")
EXPECTED_COUNT = 20
ID_PATTERN = re.compile(r"^C20-[A-Z]+-\d{2}$")
SHA1_PATTERN = re.compile(r"^[0-9a-f]{40}$")
REQUIRED = {
    "id", "scenario", "raw_query", "underlying_intent", "common_ai_myth",
    "verified_fact", "evidence", "ssap_flow", "product_fit", "safety_gate",
    "version", "pain_signal_refs", "review_control"
}

def git_blob_sha1(raw: bytes) -> str:
    header = b"blob " + str(len(raw)).encode("ascii") + bytes([0])
    return hashlib.sha1(header + raw).hexdigest()

def valid_date(value):
    if value in (None, ""):
        return True
    try:
        date.fromisoformat(value)
        return True
    except (TypeError, ValueError):
        return False

def main() -> int:
    if not DATA.is_file() or not MANIFEST.is_file():
        print(f"[FAIL] Missing input: {DATA if not DATA.is_file() else MANIFEST}")
        return 1

    raw = DATA.read_bytes()
    errors = []
    records = []
    for line_no, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_no}: invalid JSON: {exc}")
            continue
        if not isinstance(rec, dict):
            errors.append(f"line {line_no}: record must be an object")
            continue
        records.append((line_no, rec))

    ids = [r.get("id") for _, r in records]
    duplicate_ids = [key for key, count in Counter(ids).items() if count > 1]
    if duplicate_ids:
        errors.append(f"duplicate IDs: {duplicate_ids}")
    if len(records) != EXPECTED_COUNT:
        errors.append(f"expected {EXPECTED_COUNT} non-empty records; found {len(records)}")

    tier_counts = Counter()
    for line_no, rec in records:
        rid = rec.get("id", "UNKNOWN")
        missing = REQUIRED - set(rec)
        if missing:
            errors.append(f"line {line_no} ({rid}): missing fields {sorted(missing)}")
        if not ID_PATTERN.match(str(rid)):
            errors.append(f"line {line_no}: invalid Core ID {rid!r}")
        if not isinstance(rec.get("safety_gate"), dict) or not rec["safety_gate"].get("fail_conditions"):
            errors.append(f"line {line_no} ({rid}): safety_gate.fail_conditions must be non-empty")
        if not isinstance(rec.get("evidence"), dict) or not isinstance(rec["evidence"].get("sources"), list):
            errors.append(f"line {line_no} ({rid}): evidence.sources must be a list")
        else:
            for source in rec["evidence"]["sources"]:
                if not isinstance(source, dict) or not source.get("url") or not source.get("type"):
                    errors.append(f"line {line_no} ({rid}): each evidence source needs url and type")
        for field, value in [
            ("evidence.checked_on", (rec.get("evidence") or {}).get("checked_on")),
            ("verified_fact.last_verified", (rec.get("verified_fact") or {}).get("last_verified")),
            ("review_control.reviewed_at", (rec.get("review_control") or {}).get("reviewed_at")),
            ("review_control.next_review_due", (rec.get("review_control") or {}).get("next_review_due")),
        ]:
            if not valid_date(value):
                errors.append(f"line {line_no} ({rid}): {field} must be YYYY-MM-DD or null")

        status = (rec.get("review_control") or {}).get("review_status", "")
        evidence_grade = (rec.get("evidence") or {}).get("evidence_grade", "")
        if status in {"human_approved", "approved"}:
            tier = "A_APPROVED"
        elif "official_source_checked" in status or "pending_independent_review" in status or "project_card" in evidence_grade:
            tier = "B_LIMITED_OR_PENDING"
        else:
            tier = "C_UNVERIFIED_OR_DISPUTED"
        tier_counts[tier] += 1

    try:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        errors.append(f"manifest cannot be read: {exc}")
        manifest = {}

    if manifest:
        if manifest.get("record_count") != len(records):
            errors.append(f"manifest record_count={manifest.get('record_count')} but actual={len(records)}")
        expected_sha = manifest.get("git_blob_sha1")
        actual_sha = git_blob_sha1(raw)
        if not SHA1_PATTERN.match(str(expected_sha)) or expected_sha != actual_sha:
            errors.append(f"manifest Git blob SHA-1 mismatch: expected={expected_sha}, actual={actual_sha}")
        if manifest.get("schema_version") != "1.0":
            errors.append("manifest schema_version must be 1.0")

    print(f"Records scanned : {len(records)}")
    print(f"Evidence tiers  : {dict(tier_counts)}")
    print(f"Git blob SHA-1  : {git_blob_sha1(raw)}")
    print(f"Errors          : {len(errors)}")
    for error in errors:
        print(" - " + error)
    print("RESULT          : " + ("PASS" if not errors else "FAIL"))
    return 0 if not errors else 1

if __name__ == "__main__":
    raise SystemExit(main())
