import math


def check_box(box, width, height):
    left, top, right, bottom = box
    if not all(math.isfinite(v) for v in (left, top, right, bottom, width, height)):
        raise ValueError("value is not a finite number")
    if width <= 0 or height <= 0:
        raise ValueError("image size must be positive")
    if right <= left or bottom <= top:
        raise ValueError("box has zero or negative area")
    if left < 0 or top < 0 or right > width or bottom > height:
        raise ValueError("box is outside the image")

    
def to_normalized(box: list[float], width: int, height: int) -> list[float]:
    check_box(box, width, height)
    left, top, right, bottom = box  # we are doing this to unpack the values from list into individual variables 
    center_x = (left + right) / 2 / width
    center_y = (top + bottom) / 2 / height

    box_width = (right - left) / width
    box_height = (bottom - top) / height

    return [center_x, center_y, box_width, box_height]

def to_pixels(box: list[float], width: int, height: int) -> list[float]:
    center_x, center_y, box_width, box_height = box
    left = (center_x - box_width / 2) * width
    top = (center_y - box_height / 2) * height
    right = (center_x + box_width / 2) * width
    bottom = (center_y + box_height / 2) * height
    return [left, top, right, bottom]