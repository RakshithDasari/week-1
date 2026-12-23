import pytest
from boxes import to_normalized
from boxes import to_pixels
import csv


def test_simple_example():
    result = to_normalized([20, 10, 60, 50], width=200, height=100)
    assert result == pytest.approx([0.2, 0.3, 0.2, 0.4])


def test_b01():
    # the values inside are the ones that i have manually calculated on pen and paper and checked them with llm as a judge.
    my_answer = [0.5, 0.5, 0.5, 0.5]
    result = to_normalized([160, 120, 480, 360], width=640, height=480)
    assert result == pytest.approx(my_answer)

with open("fixtures/boxes.csv", newline="") as f:
    ROWS = {row["case_id"]: row for row in csv.DictReader(f)}

# fill in "ok" or "reject" for the None ones
EXPECTED = {
    "b01": "ok", "b02": "ok", "b03": "ok", "b04": "ok", "b05": "reject",
    "b06": "reject", "b07": "reject", "b08": "reject", "b09": "reject", "b10": "reject",
}


@pytest.mark.parametrize("case_id", ROWS)
def test_fixture_row(case_id):
    row = ROWS[case_id]
    width, height = int(row["width"]), int(row["height"])
    box = [float(row[key]) for key in ("left", "top", "right", "bottom")]

    assert EXPECTED[case_id] in ("ok", "reject"), "fill in EXPECTED first"

    if EXPECTED[case_id] == "reject":
        with pytest.raises(ValueError):
            to_normalized(box, width, height)
    else:
        back = to_pixels(to_normalized(box, width, height), width, height)
        assert back == pytest.approx(box, abs=0.001)