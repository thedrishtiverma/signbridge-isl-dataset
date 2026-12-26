#!/usr/bin/env python3
"""Create signer-independent train/validation/test splits from sample metadata."""
import argparse
import csv
import random
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED = {"sample_id", "signer_id", "label"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metadata_csv", type=Path)
    parser.add_argument("--output", type=Path, default=Path("metadata/splits.csv"))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--train", type=float, default=0.70)
    parser.add_argument("--validation", type=float, default=0.15)
    args = parser.parse_args()

    if args.train <= 0 or args.validation <= 0 or args.train + args.validation >= 1:
        parser.error("train and validation must be positive and sum to less than 1")
    if not args.metadata_csv.is_file():
        print(f"Metadata file not found: {args.metadata_csv}", file=sys.stderr)
        return 2

    with args.metadata_csv.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            print("Missing columns: " + ", ".join(sorted(missing)), file=sys.stderr)
            return 2
        rows = list(reader)

    if not rows:
        print("No samples found; collect and annotate data before splitting.")
        return 1

    signer_labels = defaultdict(set)
    for row in rows:
        signer = row["signer_id"].strip()
        if not signer:
            print("Every row must have a signer_id.", file=sys.stderr)
            return 1
        signer_labels[signer].add(row["label"].strip())

    signers = list(signer_labels)
    if len(signers) < 3:
        print("Need at least 3 distinct signers for three signer-independent splits.",
              file=sys.stderr)
        return 1

    random.Random(args.seed).shuffle(signers)
    n = len(signers)
    n_train = max(1, round(n * args.train))
    n_val = max(1, round(n * args.validation))
    if n_train + n_val >= n:
        n_train, n_val = n - 2, 1
    train_signers = set(signers[:n_train])
    val_signers = set(signers[n_train:n_train + n_val])
    test_signers = set(signers[n_train + n_val:])

    assignment = {}
    for signer in train_signers:
        assignment[signer] = "train"
    for signer in val_signers:
        assignment[signer] = "validation"
    for signer in test_signers:
        assignment[signer] = "test"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["sample_id", "signer_id", "label", "split"])
        writer.writeheader()
        for row in rows:
            writer.writerow({
                "sample_id": row["sample_id"],
                "signer_id": row["signer_id"],
                "label": row["label"],
                "split": assignment[row["signer_id"].strip()],
            })

    print(f"Wrote {len(rows)} sample assignments to {args.output}")
    print(f"Signers: train={len(train_signers)}, validation={len(val_signers)}, test={len(test_signers)}")
    print("Review per-class coverage in each split before model training.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
