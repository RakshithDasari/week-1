# Class guide

Only the 2D `bbox` field is used. `keypoints` and `segmentation` are ignored and
have not been verified.

## Proposed labelling rules
- One box per parcel, around its visible part.
- Overlapping parcels get separate boxes.
- Other objects are not labelled.
- "damaged box" has no examples, so it is not used.
