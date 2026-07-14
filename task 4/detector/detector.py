"""
Detector module wrapping Ultralytics YOLOv8 inference.
"""

import logging
from typing import Any, Dict, List, Optional

import torch
from ultralytics import YOLO

logger = logging.getLogger("ObjectTracker")


class Detector:
    """Wraps YOLOv8 for object detection and tracking."""

    def __init__(
        self,
        model_name: str,
        confidence: float,
        iou: float,
        imgsz: int = 640,
        device: str = "cpu",
        classes: Optional[List[int]] = None,
    ):
        logger.info(f"Loading YOLO model: {model_name}")

        self.model = YOLO(model_name)

        self.confidence = confidence
        self.iou = iou
        self.imgsz = imgsz
        self.device = device
        self.classes = classes
        self.class_names = self.model.names

    def detect_and_track(
        self,
        frame: Any,
        tracker_type: str = "bytetrack.yaml",
    ) -> List[Dict[str, Any]]:

        # Resolve device
        if self.device == "auto":
            device = 0 if torch.cuda.is_available() else "cpu"
        else:
            device = self.device

        results = self.model.track(
            source=frame,
            conf=self.confidence,
            iou=self.iou,
            imgsz=self.imgsz,
            device=device,
            classes=self.classes,
            tracker=tracker_type,
            persist=True,
            verbose=False,
        )

        detections = []

        if not results:
            return detections

        result = results[0]

        if result.boxes is None:
            return detections

        for box in result.boxes:

            x1, y1, x2, y2 = (
                box.xyxy[0]
                .cpu()
                .numpy()
                .astype(int)
            )

            confidence = float(box.conf[0])

            class_id = int(box.cls[0])

            class_name = self.class_names[class_id]

            track_id = None
            if box.id is not None:
                track_id = int(box.id[0])

            detections.append(
                {
                    "X1": x1,
                    "Y1": y1,
                    "X2": x2,
                    "Y2": y2,
                    "Confidence": confidence,
                    "ClassID": class_id,
                    "Class": class_name,
                    "TrackID": track_id,
                }
            )

        return detections