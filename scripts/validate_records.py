"""Validate the structural fields used by fto-research-evidence.

This is a schema check only. It deliberately does not judge scientific correctness.
Usage: py -3 validate_records.py records.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED = {
    "paper_id",
    "title",
    "source_path",
    "evidence_class",
    "local_evidence_status",
}
EVIDENCE_CLASSES = {
    "A_DIRECT_PRIMARY",
    "B_ABSTRACT_OR_INDEX",
    "C_METHOD_PRESENT_NOT_IMPLEMENTATION_VERIFIED",
    "D_INFERENCE",
}
LOCAL_STATUSES = {
    "VERIFIED",
    "PARTIAL",
    "NOT_VERIFIED",
    "NOT_IDENTIFIABLE",
}


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: py -3 validate_records.py records.json", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: cannot read JSON: {exc}")
        return 1
    rows = data if isinstance(data, list) else data.get("records") if isinstance(data, dict) else None
    if not isinstance(rows, list):
        print("ERROR: expected a JSON list or an object with a 'records' list")
        return 1

    errors = []
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            errors.append(f"row {i}: expected object")
            continue
        missing = sorted(REQUIRED - set(row))
        if missing:
            errors.append(f"row {i}: missing {', '.join(missing)}")
        if row.get("evidence_class") not in EVIDENCE_CLASSES:
            errors.append(f"row {i}: invalid evidence_class={row.get('evidence_class')!r}")
        if row.get("local_evidence_status") not in LOCAL_STATUSES:
            errors.append(
                f"row {i}: invalid local_evidence_status={row.get('local_evidence_status')!r}"
            )
        if "inferred_gap" in row and "author_stated_limitation" in row:
            if row.get("inferred_gap") == row.get("author_stated_limitation") and row.get("inferred_gap"):
                errors.append(f"row {i}: inferred_gap duplicates author_stated_limitation")

    if errors:
        print(f"FAIL: {len(errors)} issue(s)")
        print("\n".join(errors))
        return 1
    print(f"PASS: {len(rows)} record(s) passed structural validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
