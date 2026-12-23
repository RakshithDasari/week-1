# Week 1 | From a video frame to your first training run

Use an LLM as a tutor, coding partner and reviewer. Your job is to decide whether its output is correct. Start with your Visionquest experience. Build a reusable Python repository. Use only synthetic or permitted public inputs. Use parcels as a practice domain unless your mentor specifies a different one.

## Day 1 | Build the first version in one working day

The time boxes below total eight hours. If you get stuck, show the smallest failing example and move to an independent task. Do not invent results to fill a report.

| Time | Task | What to show |
|---|---|---|
| 30 min | Trace one Visionquest frame from source to padded input and back. Sketch the pipeline before asking the LLM to critique it. | One overlay and a plain explanation of detection, suppression and tracking. Use a synthetic frame if needed. |
| 90 min | Ask for a worked box conversion on a different example. Predict one CSV result by hand. Ask for code only after writing your test. | Conversion in both directions, rejected cases with reasons, overlays and maximum pixel error. |
| 90 min | Build a small evaluator using the four supplied CSV files. Get the LLM to challenge the edge cases. | Per-prediction decisions, missed truths and a metrics table at both thresholds. |
| 60 min | Test an intentionally broken copy. Choose a swapped dimension, an incorrect threshold operator or a reused truth. | A failing test before the repair and a passing result after it. Keep the original fixtures unchanged. |
| 75 min | Find three candidate public datasets. Ask for search terms, then check the original pages yourself. | Record source, release, image and annotation permissions, class coverage, camera view and a selection decision. Record unresolved terms. |
| 75 min | Run a first audit on an approved sample. Automate 100 image checks and 20 overlays where available. Review five overlays by eye today. | Audit counts, example IDs, a proposed split and open questions. If access is pending, test the pipeline on fixtures and mark the real audit pending. |
| 60 min | Reproduce from a clean environment, document and demonstrate. | README, commands, tests, CSV outputs, one AI-use record and a 15-minute live change with your mentor. |

### Fixture specification

- Use boxes.csv. Pixel coordinates are [left, top, right, bottom] with the origin at the top left. Convert to normalized [center x, center y, width, height] and back. Require finite values, positive image dimensions, positive area and in-frame edges. Keep intermediate precision. Target less than 0.001 pixel round-trip error. Include nonsquare, off-center, one-pixel and full-frame tests.
- Use images.csv as the inventory, including empty images. Read truth.csv and predictions.csv separately. Implement intersection over union with continuous pixel edges. For each image, take predictions in descending score order and select the highest-overlap unmatched truth of the same class. Accept a match at or above the threshold. Each truth may match once. Use all predictions without further suppression.
- Evaluate separately at 0.50 and 0.75. Include IDs, IoU and decision per prediction, missed truth IDs, counts per image, total TP, FP, FN, pooled precision, recall and F1. Mark undefined rates NA. Explain a duplicate, wrong class, miss and empty frame. Check the exact threshold by hand. Use a standard evaluator for later AP reporting.

## Days 2–5 | Apply it to real data

**Day 2 — Verify the data.** Confirm the selected source with your mentor first. Inspect 100 images across conditions and 20 overlays, or all available if fewer. Separate confirmed negatives from missing labels. Review the whole release programmatically. Write a class guide and keep a rejection log. Check original terms for both images and annotations. An assistant's summary is a lead only.

**Day 3 — Protect the evaluation.** Define independent groups, identify repeated frames and near duplicates, and freeze a split manifest. Plant a duplicate in a disposable copy and demonstrate that the check fails. Run known-perfect and empty predictions through the evaluator. Compare the library and your code under equivalent settings. Document any difference.

**Day 4 — Train on a tiny set.** After data review and compute approval, start a small detector such as YOLOv8n from fresh initialization, including its backbone. Disable pretrained loads and resume. Save the resolved config, seed, initial state fingerprint and logs. Try to overfit 8–16 verified positives with strong augmentation off. Use a fixed compute cap. Plot the learning curve and show prediction overlays. If it fails, isolate the cause before scaling.

**Day 5 — Prove reproducibility.** Interrupt a tiny run safely, restore it and show that the step, optimizer and learning-rate schedule continue. Have a teammate repeat the smoke test from the README. Present one failure, its evidence, and a proposed full-run budget. A tiny overfit result is a pipeline check. It cannot establish performance on new images.

**If blocked**, use synthetic data for loader and evaluator tests, write the configuration and verify the CPU path. Label actual public training pending. Keep company data, private logs, credentials and weights out of shared prompts and public repositories.
