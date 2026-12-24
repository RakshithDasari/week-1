"""Draw overlays for the valid boxes and one letterbox example."""
import csv
from pathlib import Path

import cv2
import numpy as np

from boxes import to_normalized, to_pixels

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"
VALID = ["b01", "b02", "b03", "b04"]


def read_boxes():
    with open(ROOT / "fixtures" / "boxes.csv", newline="") as f:
        for row in csv.DictReader(f):
            if row["case_id"] in VALID:
                box = [float(row[k]) for k in ("left", "top", "right", "bottom")]
                yield row["case_id"], int(row["width"]), int(row["height"]), box


def draw_box(image, box, color):
    left, top, right, bottom = [round(v) for v in box]
    cv2.rectangle(image, (left, top), (right - 1, bottom - 1), color, 3)


def label(image, text, x):
    cv2.putText(image, text, (x, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 1)


def frame_with_box(width, height, box):
    image = np.full((height, width, 3), 90, np.uint8)
    draw_box(image, box, (0, 255, 0))
    return image


def box_overlays():
    """Convert each box there and back, draw the result and report the error."""
    max_error = 0.0
    sheet = np.full((440, 1600, 3), 255, np.uint8)
    for i, (case_id, width, height, box) in enumerate(read_boxes()):
        back = to_pixels(to_normalized(box, width, height), width, height)
        max_error = max(max_error, *(abs(a - b) for a, b in zip(box, back)))
        image = frame_with_box(width, height, back)
        scale = min(1, 390 / max(width, height))
        small = cv2.resize(image, (round(width * scale), round(height * scale)))
        x = i * 400 + 5
        sheet[40:40 + small.shape[0], x:x + small.shape[1]] = small
        label(sheet, f"{case_id} {width}x{height}", x)
        if box[2] - box[0] < 5:  # too small to see, so point at it
            point = (x + round(box[0] * scale), 40 + round(box[1] * scale))
            cv2.circle(sheet, point, 14, (0, 0, 255), 2)
            label(sheet, "1px box", point[0] + 18)
    cv2.imwrite(str(REPORTS / "overlay_boxes.png"), sheet)
    return max_error


def letterbox_overlay(size=640):
    """Source frame -> padded square -> box mapped back to the source."""
    _, width, height, box = next(read_boxes())
    scale = min(size / width, size / height)
    new_w, new_h = round(width * scale), round(height * scale)
    pad_x, pad_y = (size - new_w) // 2, (size - new_h) // 2

    padded_box = [v * scale + (pad_x if i % 2 == 0 else pad_y) for i, v in enumerate(box)]
    back = [(v - (pad_x if i % 2 == 0 else pad_y)) / scale for i, v in enumerate(padded_box)]

    source = frame_with_box(width, height, box)
    padded = np.zeros((size, size, 3), np.uint8)
    padded[pad_y:pad_y + new_h, pad_x:pad_x + new_w] = cv2.resize(source, (new_w, new_h))
    draw_box(padded, padded_box, (0, 255, 255))

    sheet = np.full((size + 40, width + size + 20, 3), 255, np.uint8)
    sheet[40:40 + height, 0:width] = source
    sheet[40:40 + size, width + 20:] = padded
    label(sheet, f"source {width}x{height}", 5)
    label(sheet, f"padded {size}x{size}", width + 25)
    cv2.imwrite(str(REPORTS / "overlay_letterbox.png"), sheet)
    return padded_box, back


if __name__ == "__main__":
    print("max round-trip pixel error:", box_overlays())
    padded_box, back = letterbox_overlay()
    print("padded box:", padded_box)
    print("mapped back:", back)
