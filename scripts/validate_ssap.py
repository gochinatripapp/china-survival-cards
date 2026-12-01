#!/usr/bin/env python3
"""Validate SSAP Markdown cards without external dependencies.

The validator intentionally fails closed: a missing/empty safety field, duplicate
unit ID, missing required card metadata, or malformed Action Unit is a CI error.
It validates structure only; it does not fact-check operational claims.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CARD_FILES = [
    ROOT / "SSAP_Card_1_Alipay.md",
    ROOT / "SSAP_Card_2_DiDi.md",
    ROOT / "SSAP_Card_3_Zhangjiajie.md",
    ROOT / "SSAP_Card_4_Medical_ER.md",
]
REQUIRED_FIELDS = [
    "TRIGGER", "ACTION", "PRECONDITION",
    "RED LINE", "RECOVERY", "SHOW THIS",
]
REQUIRED_METADATA = [
    "id", "title", "protocol", "card_version", "schema_version",
    "language", "jurisdiction", "topic", "applies_to",
    "evidence_grade", "last_verified", "content_status",
]
UNIT_RE = re.compile(r"^## ACTION UNIT:\s*([A-Z0-9][A-Z0-9-]+)\s*$", re.M)
FIELD_RE = re.compile(r"^### (TRIGGER|ACTION|PRECONDITION|RED LINE|RECOVERY|SHOW THIS)\s*$", re.M)
DATE_RE = re.compile(r"^last_verified:\s*['\"]?(\d{4}-\d{2}-\d{2})['\"]?\s*$", re.M)


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    return text[4:end]


def scalar_or_list_present(block, key):
    match = re.search(rf"^{re.escape(key)}:\s*(.*?)\s*$", block, re.M)
    return bool(match and match.group(1).strip() not in ("", "[]", "null", '""', "''"))


def validate_card(path, seen_ids):
    text = path.read_text(encoding="utf-8")
    errors = []
    fm = frontmatter(text)
    if fm is None:
        return [f"{path.name}: missing or malformed YAML front matter"], 0

    for key in REQUIRED_METADATA:
        if not scalar_or_list_present(fm, key):
            errors.append(f"{path.name}: missing required metadata '{key}'")

    date = DATE_RE.search(fm)
    if not date:
        errors.append(f"{path.name}: last_verified must be an ISO YYYY-MM-DD date")

    matches = list(UNIT_RE.finditer(text))
    if not matches:
        errors.append(f"{path.name}: no ACTION UNIT blocks found")

    for index, match in enumerate(matches):
        unit_id = match.group(1)
        if unit_id in seen_ids:
            errors.append(f"{path.name}: duplicate unit_id '{unit_id}' (also in {seen_ids[unit_id]})")
        else:
            seen_ids[unit_id] = path.name

        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        block = text[start:end]
        fields = list(FIELD_RE.finditer(block))
        names = [item.group(1) for item in fields]

        for required in REQUIRED_FIELDS:
            if names.count(required) != 1:
                errors.append(f"{path.name}:{unit_id}: expected exactly one '{required}' heading, found {names.count(required)}")

        positions = [names.index(field) for field in REQUIRED_FIELDS if field in names]
        if positions != sorted(positions):
            errors.append(f"{path.name}:{unit_id}: required headings are out of canonical order")

        for field_index, field_match in enumerate(fields):
            field_end = fields[field_index + 1].start() if field_index + 1 < len(fields) else len(block)
            body = block[field_match.end():field_end].strip()
            if not body:
                errors.append(f"{path.name}:{unit_id}: '{field_match.group(1)}' is empty")

    return errors, len(matches)


def main():
    all_errors = []
    seen_ids = {}
    total_units = 0

    for path in CARD_FILES:
        if not path.exists():
            all_errors.append(f"Required card missing: {path.relative_to(ROOT)}")
            continue
        errors, count = validate_card(path, seen_ids)
        all_errors.extend(errors)
        total_units += count

    if all_errors:
        print("SSAP validation FAILED")
        for error in all_errors:
            print(f"- {error}")
        return 1

    print(f"SSAP validation PASSED: {len(CARD_FILES)} cards, {total_units} unique Action Units.")
    print("All required metadata and six non-empty fields are present in canonical order.")
    print("NOTE: Structural validation is not external fact-checking or legal review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
