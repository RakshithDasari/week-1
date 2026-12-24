import pytest
from evaluator import iou, match, metrics, load_boxes


# small helper so I don't have to write the full dictionary again and again
def box(id, coords, label="parcel", score=0.9):
    return {"id": id, "box": coords, "label": label, "score": score}


# checking the basic IoU cases: exact same box, partly overlapping, not touching at all
def test_iou():
    assert iou([0, 0, 10, 10], [0, 0, 10, 10]) == 1
    assert iou([0, 0, 10, 10], [5, 0, 15, 10]) == pytest.approx(1 / 3)
    assert iou([0, 0, 10, 10], [20, 20, 30, 30]) == 0


# two guesses for one parcel: only the higher score one should count, the other is a false alarm
def test_truth_is_used_only_once():
    truths = [box("g", [0, 0, 10, 10])]
    preds = [box("a", [0, 0, 10, 10], score=0.9), box("b", [0, 0, 10, 10], score=0.8)]
    decisions, missed = match(preds, truths, 0.5)
    assert [d[3] for d in decisions] == ["TP", "FP"]
    assert missed == []


# IoU is exactly 0.5 here, so it should pass (>= and not just >)
def test_exact_threshold_is_accepted():
    decisions, _ = match([box("a", [0, 0, 5, 10])], [box("g", [0, 0, 10, 10])], 0.5)
    assert decisions[0][3] == "TP"


# box is perfect but the label is wrong, so it is FP and the real parcel is missed
def test_wrong_class():
    decisions, missed = match([box("a", [0, 0, 10, 10], label="bag")], [box("g", [0, 0, 10, 10])], 0.5)
    assert decisions[0][3] == "FP"
    assert missed == ["g"]


# nothing in the image and nothing predicted: should not crash, and rates are NA
def test_empty_frame():
    assert match([], [], 0.5) == ([], [])
    assert metrics(0, 0, 0) == ("NA", "NA", "NA")


# a box which is just a dot has no area, we should get a clear error and not divide by zero
def test_zero_area_boxes_are_rejected():
    with pytest.raises(ValueError):
        iou([5, 5, 5, 5], [5, 5, 5, 5])


# run the whole truth file through the evaluator with two extreme "students"
def score_all(make_predictions):
    truths = load_boxes("truth.csv", "truth_id")
    tp = fp = fn = 0
    for image in {t["image"] for t in truths}:
        here = [t for t in truths if t["image"] == image]
        decisions, missed = match(make_predictions(here), here, 0.5)
        tp += sum(d[3] == "TP" for d in decisions)
        fp += sum(d[3] == "FP" for d in decisions)
        fn += len(missed)
    return metrics(tp, fp, fn)


def test_perfect_predictions():
    assert score_all(lambda truths: [dict(t, score=1.0) for t in truths]) == (1, 1, 1)


def test_empty_predictions():
    assert score_all(lambda truths: []) == ("NA", 0, 0)
