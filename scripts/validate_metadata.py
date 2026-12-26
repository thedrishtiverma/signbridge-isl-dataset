#!/usr/bin/env python3
"""Validate SIGNBRIDGE sample metadata without opening participant media."""
import argparse
import csv
import sys
from pathlib import Path

REQUIRED = {
    "sample_id", "sign_language", "task_type", "label", "relative_path",
    "signer_id", "session_id", "source", "license_or_consent_ref",
    "label_verified_by", "split",
}
VALID_TASKS = {"static", "dynamic"}
VALID_SPLITS = {"", "train", "validation", "test"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--root", type=Path, default=Path("."),
                        help="Dataset repository root (default: current directory)")
    args = parser.parse_args()

    if not args.csv_file.exists():
        print(f"ERROR: metadata file not found: {args.csv_file}", file=sys.stderr)
        return 2

    errors = []
    seen_ids = set()
    seen_paths = set()
    with args.csv_file.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            errors.append("Missing columns: " + ", ".join(sorted(missing)))
        for line, row in enumerate(reader, start=2):
            sid = (row.get("sample_id") or "").strip()
            if not sid:
                errors.append(f"Line {line}: sample_id is empty")
            elif sid in seen_ids:
                errors.append(f"Line {line}: duplicate sample_id {sid!r}")
            seen_ids.add(sid)

            if (row.get("sign_language") or "").strip().upper() != "ISL":
                errors.append(f"Line {line}: sign_language must be ISL")
            task = (row.get("task_type") or "").strip().lower()
            if task not in VALID_TASKS:
                errors.append(f"Line {line}: task_type must be static or dynamic")
            for field in ("label", "relative_path", "signer_id", "session_id",
                          "source", "license_or_consent_ref", "label_verified_by"):
                if not (row.get(field) or "").strip():
                    errors.append(f"Line {line}: {field} is empty")

            split = (row.get("split") or "").strip().lower()
            if split not in VALID_SPLITS:
                errors.append(f"Line {line}: split must be blank, train, validation or test")

            rel = (row.get("relative_path") or "").strip()
            if rel:
                path = Path(rel)
                if path.is_absolute() or ".." in path.parts:
                    errors.append(f"Line {line}: unsafe relative_path {rel!r}")
                elif rel in seen_paths:
                    errors.append(f"Line {line}: duplicate relative_path {rel!r}")
                seen_paths.add(rel)
                if not (args.root / path).is_file():
                    errors.append(f"Line {line}: file does not exist: {rel}")

    if errors:
        print("\n".join("ERROR: " + e for e in errors), file=sys.stderr)
        print(f"\nValidation failed with {len(errors)} issue(s).", file=sys.stderr)
        return 1
    print("Metadata validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
