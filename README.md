# Week 1: From a video frame to a first training run

## Aim

The goal of this project is to build and check the basics of a parcel detector: a model
that looks at a picture and draws a box around each parcel.

The focus is on being able to trust the results before spending time on full training.
That means checking the box maths, the scoring code, the data, the data split and the
training setup, one at a time.

An LLM was used as a tutor and coding partner. The notes are in
[reports/journal.md](reports/journal.md).

## What was done each day

**Day 1: Building the tools.** I wrote code to convert boxes between pixel positions
and the 0 to 1 format that YOLO uses, and a small evaluator that marks predictions as
right or wrong. I then broke a copy of the evaluator on purpose to confirm that the
tests catch the mistake. I also sketched the full video pipeline and compared candidate
datasets.

**Day 2: Checking the data.** I audited Parcel2D Real, which has 390 photos and 532
boxes. Code checked every image and box, and 100 images were also inspected by eye. The
dataset lists a "damaged box" class, but it has no examples, so only one class (parcel)
is used.

**Day 3: Protecting the evaluation.** I grouped look-alike photos and split them into
train, validation and test sets, so that near copies stay in the same set. The split is
frozen. I also checked the evaluator against perfect predictions, empty predictions and
the standard library, pycocotools.

**Day 4: A tiny training run.** I trained a small model (YOLOv8n) from scratch on only
16 training images, to see whether it could memorise them.

**Day 5: Stopping and resuming.** I stopped a training run halfway on purpose, resumed
it, and compared it with a run that was never stopped. I also estimated how long full
training would take.

## Setting up

You need Git and Python 3.11 (the version used here). These steps are for Windows
PowerShell.

```powershell
git clone https://github.com/RakshithDasari/week-1.git
cd week-1
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks the activate step, run
`Set-ExecutionPolicy -Scope Process RemoteSigned` and try again.

## Smoke test

A smoke test is a quick check that everything runs. It works on a normal laptop with the
small sample files in `fixtures/`. No GPU or dataset download is needed.

Run these from the project folder:

| Step | Command | What you should see |
|---|---|---|
| 1 | `python -m pytest` | 20 passed |
| 2 | `python src\evaluator.py` | 0.50: 3 TP, 3 FP, 2 FN. 0.75: 2 TP, 4 FP, 3 FN |
| 3 | `python src\compare.py` | My counts and the library's counts are the same |
| 4 | `python src\overlay.py` | A round-trip error far below 0.001 pixels |

TP means a correct detection, FP a wrong one and FN a parcel that was missed. The two
numbers, 0.50 and 0.75, are how closely a predicted box must overlap the true box to
count as correct.

### Training notebook (optional, needs a GPU)

1. Open `notebook/parcel_train.ipynb` in Google Colab and choose a T4 GPU.
2. Upload `reports/split_manifest.csv`, `src/boxes.py` and `src/evaluator.py`.
3. Run the cells from top to bottom. The dataset download is about 2 GB.
4. The first cell should print a manifest md5 of `e59efe6914a190d11b2e7876ae4a975a`.

## Results

| Check | Result |
|---|---|
| Evaluator on the sample files, IoU 0.50 | Precision 0.50, recall 0.60, F1 0.55 |
| Evaluator on the sample files, IoU 0.75 | Precision 0.33, recall 0.40, F1 0.36 |
| Comparison with pycocotools | Same TP, FP and FN counts |
| Data audit | No images rejected |
| Data split | 273 train, 59 validation, 58 test |
| Tiny training run | 20 TP, 0 FP, 0 FN on its own 16 images |
| Stop and resume | Step and learning rate matched on all 40 epochs |
| Full training estimate (T4) | About 17 minutes for 100 epochs, plus setup and download |

The evaluator scores come from made-up sample predictions. They test the scoring code,
not a model.

## What these results do not show

- **The model is not ready for use.** A perfect score on 16 images it has already seen
  shows that the pipeline works, not that it can find parcels in new photos.
- **Full training has not been done.**
- **The split may not be perfect.** Some similar photos may still be in different sets.
  Validation has only 3 groups and test has 4.
- **The resume check is limited.** It compared step and learning rate, not losses or
  model weights.
- **Video tracking is only sketched** in [docs/pipeline.md](docs/pipeline.md).
- **Teammate testing is still open.** The result will be added after they try the smoke test.

## Folders

| Folder | Contents |
|---|---|
| `src/` | Code |
| `tests/` | Automated tests |
| `fixtures/` | Sample files (do not edit) |
| `broken/` | Copy of the evaluator used for the broken copy test |
| `notebook/` | Data audit, data split and training, run in Colab |
| `reports/` | Results, pictures and journal |
| `docs/` | Assignment and pipeline sketch |

## Data

Parcel2D Real by Naumann et al., licensed CC BY 4.0:
https://zenodo.org/record/8031971

Some pictures in `reports/` and the notebooks show these images with boxes drawn on them.
