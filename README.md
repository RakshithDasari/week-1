# Week 1: Parcel detection basics

Box format conversion, a small detection evaluator and a data audit.

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
python -m pytest            # tests
python src\evaluator.py     # writes CSV results to reports/
python src\overlay.py      # draws box overlays in reports/
python src\compare.py      # compares the evaluator with pycocotools
```

## Folders

- `src/` code, `tests/` tests, `fixtures/` sample CSVs (do not edit)
- `broken/` deliberately broken copy
- `reports/` results, audit overlays, journal
- `notebook/` Parcel2D audit and data split (run in Colab)

## Status

- Box conversion, evaluator and broken copy test: done
- Data audit: done, dataset approved
- Data split and evaluation checks: done
- Training: not started

## Data

Parcel2D Real, Naumann et al., CC BY 4.0, https://zenodo.org/record/8031971
(overlay images in `reports/audits/` have boxes drawn on them)
