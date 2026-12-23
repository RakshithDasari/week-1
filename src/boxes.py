def to_normalized(box: list[float], width: int, height: int) -> list[float]:
    left, top, right, bottom = box  # we are doing this to unpack the values from list into individual variables 
    center_x = (left + right) / 2 / width
    center_y = (top + bottom) / 2 / height

    box_width = (right - left) / width
    box_height = (bottom - top) / height
    
    return [center_x, center_y, box_width, box_height]