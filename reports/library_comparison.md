# Evaluator vs pycocotools
Same inputs, IoU 0.5 and 0.75, all predictions, all box sizes.
Both give TP/FP/FN of 3/3/2 at 0.5 and 2/4/3 at 0.75. No difference on these fixtures.
The library also reports AP, which my evaluator does not compute.
