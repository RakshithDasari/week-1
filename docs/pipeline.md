# VisionQuest pipeline (one frame)

```
Source frame (640x480)
  -> Letterbox: resize keeping shape, then pad (80 px top and bottom for 640x640)
  -> YOLOv8: many candidate boxes, each with class scores
  -> Confidence filter + NMS: drop weak and duplicate boxes
  -> Map back: remove padding, undo scale
  -> ByteTrack: give the same object the same ID across frames (video only)
  -> Draw boxes and save results
```

- Detection: finding boxes and classes in one frame.
- Suppression (NMS): removing extra boxes on the same object.
- Tracking: linking boxes over time.
- Note: 640x640 is the worked example. Ultralytics prediction with a .pt model
  usually pads only up to a multiple of 32.