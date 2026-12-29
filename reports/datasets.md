# Candidate datasets

Checked from the web pages on 23 Dec 2026, with LLM help. Image contents not verified yet.

| Field | Parcel2D Real | SCD (Stacked Carton) | Boxes on a Conveyer Belt | parcel-detect |
|---|---|---|---|---|
| Source | https://zenodo.org/record/8031971 | https://github.com/yancie-yjr/scd.github.io | https://universe.roboflow.com/mohamed-traore-2ekkp/boxes-on-a-conveyer-belt | https://universe.roboflow.com/test-o3fl8/parcel-detect-p7xvl |
| Release | v1.0, 13 June 2023 | Paper 2021 | 8 versions | 2 versions |
| Images | 390, audited | 16,136 | 33 | 3,108 |
| Image licence | CC BY 4.0 | CC BY-NC-SA 4.0 | CC BY 4.0 | CC BY 4.0 (page claim) |
| Annotation licence | Not stated separately | Not stated separately | Not stated separately | Not stated separately |
| Classes | "normal box" and "damaged box" (no examples) | Carton | box, stray class g | Boxes |
| Camera view | Camera rig on tripod, angle not stated | Warehouse and internet images | Not stated | Not stated |
| Decision | Picked, approved | Backup | Small backup | Hold |
| Reason | Own photos, clear licence | Non-commercial only | Too few images, source unknown | Some filenames contain gettyimages |

## Unresolved
- Parcel2D Real: class names, camera angle, and how accurate the semi-automatic labels are.
- SCD: older project text says academic use only.
- Conveyor boxes and parcel-detect: who owns the original photos.

## Decision (24 Dec 2026)
Picked Parcel2D Real for the audit. Status: approved.

Licence checked by me on the Zenodo page (24 Dec 2026): CC BY 4.0 (Rights section).
Use is allowed with credit. No separate statement seen for annotations.

## Frozen split
Images were grouped by an 8x8 fingerprint at cut-off 3, and whole groups were assigned
to train, validation and test: 273/59/58 images.
Manifest: `split_manifest.csv`, md5 e59efe6914a190d11b2e7876ae4a975a.

Limitations: validation has 3 groups and test has 4, and 38 pairs at distance 4 cross
splits, so some near duplicates may remain.

Open question: why the original test folder has 294 images when the paper says 297.
