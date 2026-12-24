"""Compare my evaluator with pycocotools on the same fixture files."""
import contextlib
import io

from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval

from evaluator import load_boxes, match, read_csv

images = [r["image_id"] for r in read_csv("images.csv")]
truths = load_boxes("truth.csv", "truth_id")
predictions = load_boxes("predictions.csv", "prediction_id")
labels = sorted({b["label"] for b in truths + predictions})


def to_coco(boxes):
    """COCO wants numbers for ids and [left, top, width, height] boxes."""
    rows = []
    for number, b in enumerate(boxes, 1):
        left, top, right, bottom = b["box"]
        rows.append({
            "id": number,
            "image_id": images.index(b["image"]) + 1,
            "category_id": labels.index(b["label"]) + 1,
            "bbox": [left, top, right - left, bottom - top],
            "area": (right - left) * (bottom - top),
            "iscrowd": 0,
            "score": b["score"],
        })
    return rows


def library_counts(threshold):
    with contextlib.redirect_stdout(io.StringIO()):  # hide the library's messages
        gt = COCO()
        gt.dataset = {
            "images": [{"id": i} for i in range(1, len(images) + 1)],
            "categories": [{"id": i} for i in range(1, len(labels) + 1)],
            "annotations": to_coco(truths),
        }
        gt.createIndex()
        run = COCOeval(gt, gt.loadRes(to_coco(predictions)), "bbox")
        run.params.iouThrs = [threshold]
        run.params.areaRng = [[0, 1e10]]
        run.params.areaRngLbl = ["all"]
        run.evaluate()

    tp = fp = found = 0
    for result in run.evalImgs:
        if result is None:
            continue
        matched = result["dtMatches"][0] > 0
        tp += int(matched.sum())
        fp += int((~matched).sum())
        found += int((result["gtMatches"][0] > 0).sum())
    return tp, fp, len(truths) - found


def my_counts(threshold):
    tp = fp = fn = 0
    for image in images:
        decisions, missed = match(
            [p for p in predictions if p["image"] == image],
            [t for t in truths if t["image"] == image],
            threshold,
        )
        tp += sum(d[3] == "TP" for d in decisions)
        fp += sum(d[3] == "FP" for d in decisions)
        fn += len(missed)
    return tp, fp, fn


for threshold in (0.50, 0.75):
    print(threshold, "mine (tp, fp, fn):", my_counts(threshold),
          " library:", library_counts(threshold))
