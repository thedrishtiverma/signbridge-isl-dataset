# SIGNBRIDGE ISL Dataset

A carefully documented dataset workspace for **Indian Sign Language (ISL)** gesture-recognition research by the SIGNBRIDGE project team.

**Current status: dataset structure and collection protocol initialized. No participant samples are included yet.** This repository does not claim to contain a complete or validated ISL dataset.

## What this repository is for

- Collecting consented samples of selected ISL alphabet signs.
- Maintaining labels, signer-independent metadata and dataset provenance.
- Preparing reproducible train/validation/test splits that keep each signer in one split.
- Adding a small dynamic-sign collection only after the static dataset is established.

## Dataset scope

### Phase 1: static alphabet
The initial collection target is the ISL alphabet classes A-Z, subject to verification of the sign forms and label conventions with reliable ISL references or an ISL-competent reviewer. Each class should include multiple samples from multiple signers and varied recording conditions.

### Phase 2: dynamic signs (optional)
A small vocabulary of dynamic signs may be added after the static pipeline is working. Dynamic samples must preserve temporal information as video clips or frame/landmark sequences. A still image is not a complete dynamic-sign sample.

## Repository structure

```text
data/
  raw/static/             # consented raw images; not committed by default
  raw/dynamic/            # consented video clips; not committed by default
  processed/              # generated features; not committed by default
  README.md
metadata/
  metadata_template.csv
  dynamic_signs_template.csv
labels/
  static_alphabet.csv
  README.md
docs/
  DATASET_CARD.md
  COLLECTION_PROTOCOL.md
  PARTICIPANT_CONSENT_TEMPLATE.md
scripts/
  validate_metadata.py
  make_splits.py
```

## Quick start

1. Read [the collection protocol](docs/COLLECTION_PROTOCOL.md).
2. Verify each sign label with an ISL-competent reviewer and record the reference.
3. Obtain informed consent before recording anyone.
4. Store raw media locally in the documented folder structure. Do not upload identifiable recordings publicly without explicit permission.
5. Copy the metadata template and fill one row per sample.
6. Validate metadata:

```bash
python scripts/validate_metadata.py metadata/metadata_template.csv --root .
```

7. Create signer-independent splits after the metadata is complete:

```bash
python scripts/make_splits.py metadata/metadata.csv --output metadata/splits.csv
```

## Metadata conventions

- One row represents one sample, not one signer.
- Use pseudonymous signer IDs such as `S001`; do not put names, phone numbers, enrollment numbers or other direct identifiers in the dataset.
- `relative_path` is relative to the repository root.
- `sign_language` must be `ISL` for this dataset.
- `label_verified_by` should identify the reviewer by an agreed pseudonym/role, not expose private information.
- Keep consent records separately in restricted storage. Record only a consent reference code in metadata.

## Important research integrity notes

- **WLASL is American Sign Language (ASL), not ISL.** Do not use it as ISL ground-truth training data or relabel it as ISL.
- Do not scrape social-media videos or reuse third-party images without permission and a compatible license.
- Do not split adjacent frames or samples from the same signer across train and test. The provided split script groups by signer.
- Record exclusions, class imbalance, recording conditions and known limitations.
- This dataset, when collected, will represent only its documented vocabulary and sample population. It is not a complete representation of ISL.

## Data availability

At initialization, this repository contains templates, documentation and validation utilities only. The dataset becomes available only after samples have been collected, reviewed and shared under appropriate consent and licensing terms.

## Related project

Recognition application and ML experiments: https://github.com/thedrishtiverma/signbridge
