import csv
from pathlib import Path

def iou(a: list[float], b: list[float]) -> float:
    for box in (a, b):
        if not (box[2] > box[0] and box[3] > box[1]):
            raise ValueError("box has zero or negative area")
    overlap_w = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    overlap_h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    overlap = overlap_w * overlap_h
    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])
    return overlap / (area_a + area_b - overlap)


def match(predictions: list[dict], truths: list[dict], threshold: float):
    used = set()
    decisions = []
    for p in sorted(predictions, key=lambda p: p["score"], reverse=True):
        best_id, best_iou = None, 0.0
        for t in truths:
            if t["id"] in used or t["label"] != p["label"]:
                continue
            value = iou(p["box"], t["box"])
            if value > best_iou:
                best_id, best_iou = t["id"], value
        if best_id is not None and best_iou >= threshold:
            used.add(best_id)
            decisions.append((p["id"], best_id, best_iou, "TP"))
        else:
            decisions.append((p["id"], "", best_iou, "FP"))
    missed = [t["id"] for t in truths if t["id"] not in used]
    return decisions, missed

def metrics(tp: int, fp: int, fn: int):
    precision = tp / (tp + fp) if tp + fp else "NA"
    recall = tp / (tp + fn) if tp + fn else "NA"
    f1 = 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else "NA"
    return precision, recall, f1


def read_csv(name: str) -> list[dict]:
    with open(Path("fixtures") / name, newline="") as f:
        return list(csv.DictReader(f))


def load_boxes(name: str, id_column: str) -> list[dict]:
    rows = []
    for r in read_csv(name):
        rows.append({
            "image": r["image_id"],
            "id": r[id_column],
            "label": r["label"],
            "score": float(r.get("score", 0)),
            "box": [float(r[k]) for k in ("left", "top", "right", "bottom")],
        })
    return rows


def write_csv(name: str, header: list[str], rows: list):
    with open(Path("reports") / name, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

def main():
    images = [r["image_id"] for r in read_csv("images.csv")]
    truths = load_boxes("truth.csv", "truth_id")
    predictions = load_boxes("predictions.csv", "prediction_id")
    summary = []

    for threshold in (0.50, 0.75):
        all_decisions, all_missed, per_image = [], [], []
        total_tp = total_fp = total_fn = 0
        for image in images:
            decisions, missed = match(
                [p for p in predictions if p["image"] == image],
                [t for t in truths if t["image"] == image],
                threshold,
            )
            tp = sum(d[3] == "TP" for d in decisions)
            fp = len(decisions) - tp
            fn = len(missed)
            total_tp, total_fp, total_fn = total_tp + tp, total_fp + fp, total_fn + fn
            per_image.append((image, tp, fp, fn))
            all_decisions += [(image, *d) for d in decisions]
            all_missed += [(image, m) for m in missed]

        tag = f"{threshold:.2f}"
        write_csv(f"decisions_{tag}.csv",
                  ["image_id", "prediction_id", "truth_id", "iou", "decision"], all_decisions)
        write_csv(f"missed_{tag}.csv", ["image_id", "truth_id"], all_missed)
        write_csv(f"per_image_{tag}.csv", ["image_id", "tp", "fp", "fn"], per_image)
        summary.append((tag, total_tp, total_fp, total_fn, *metrics(total_tp, total_fp, total_fn)))

    header = ["threshold", "tp", "fp", "fn", "precision", "recall", "f1"]
    write_csv("metrics.csv", header, summary)
    print(header)
    for row in summary:
        print(row)


if __name__ == "__main__":
    main()