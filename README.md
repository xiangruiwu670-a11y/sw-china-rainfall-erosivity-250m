# Southwestern China rainfall erosivity, 250 m (2015–2024)

Private manuscript code preparation repository for the rainfall erosivity dataset in mountainous southwestern China.

**Status: archived-code inventory, not a complete reproducible release.** This repository preserves 25 supplied Python/R scripts without changing their contents. It does not establish which archived configuration generated the published data, and it has not regenerated the dataset or manuscript tables. Keep this repository private during manuscript preparation and peer review.

Dataset record: https://doi.org/10.11888/Atmos.tpdc.303471

## Contents

- `archive/original/`: byte-preserved scripts, including distinct versions with the same filename.
- `manifest.json`: original relative paths, SHA-256 checksums, roles and static syntax-check results.
- `docs/CODE_INVENTORY.md`: code-to-workflow mapping and script selection.
- `docs/REVIEW_NOTES_ZH.md`: known implementation issues and missing production components.
- `docs/ENVIRONMENT.md`: dependencies inferred from source imports, without invented version pins.
- `docs/PRODUCTION_CONFIGURATION_TEMPLATE.json`: a checklist to record the actual release configuration; no script currently reads it.
- `verify_archive.py`: verify archived-file checksums and Python syntax using only the standard library.

## Workflow represented in the available archive

1. Compute original IMERG daily rainfall proportions and multiply by supplied monthly downscaled rainfall.
2. Estimate daily rainfall erosivity from raster rainfall and station rainfall.
3. Aggregate annual totals and redistribute an annual linear correction to daily values.
4. Aggregate daily estimates to longer periods, sample rasters at stations and calculate evaluation statistics.
5. Prepare evaluation figures.

The archive does **not** contain a verified complete implementation of monthly MGWR/TL-MGWR fitting, adaptive NDVI lag construction, coefficient interpolation, monthly model selection, GDA bias correction, or the common-grid external-product comparison. These steps must be supplied before describing the repository as the complete dataset production workflow.

## Checking this archive

From the repository directory, run:

```console
python verify_archive.py
```

This verifies preservation and syntax only. Do not execute all archived scripts as a pipeline: they contain machine-specific paths, independent run configurations, optional utilities and known issues. Some scripts overwrite outputs. First work on copies, select the actual production configuration and use a new output directory.

## Scientific interpretation

Station erosivity estimates derived from daily rainfall are model-based references. They are not direct event EI30 observations. Comparisons using separate uncorrected/corrected station references must identify the reference for each scheme; they do not by themselves demonstrate an accuracy gain against a common independent truth.

The intended product period is **2015–2024** on a **250 m grid**. Archived path labels containing other periods or resolutions do not establish the actual published processing configuration. Raw station files, raster datasets, manuscript files and account credentials are excluded from this code-only package.

## Access and release

During peer review, provide editors/reviewers with the appropriate code package through the submission system or another journal-approved confidential route; a private repository link alone does not grant access. Before public release, complete the missing workflow, resolve the issues, validate against frozen input/output pairs, confirm contributor and third-party code rights, choose a license and archive a tagged version with a persistent identifier if appropriate. No software license is granted by this preparation repository.
