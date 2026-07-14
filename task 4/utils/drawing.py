"""
Visualization utilities for drawing on frames using OpenCV.
"""

import cv2
import datetime
from typing import Dict, Any, Tuple, List

class Drawer:
    """Handles all drawing operations on video frames."""
    
    # Pre-defined colors for different classes (BGR format)
    COLORS = [
        (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), 
        (0, 255, 255), (255, 0, 255), (192, 192, 192), (128, 128, 128), 
        (128, 0, 0), (128, 128, 0), (0, 128, 0), (128, 0, 128), 
        (0, 128, 128), (0, 0, 128)
    ]
    
    def __init__(self, config: Any):
        """
        Args:
            config: VisualizationConfig object containing boolean flags.
        """
        self.config = config

    def _get_color(self, class_id: int) -> Tuple[int, int, int]:
        """Returns a consistent color for a given class ID."""
        return self.COLORS[class_id % len(self.COLORS)]

    def draw_detections(self, frame: Any, detections: List[Dict[str, Any]]) -> Any:
        """
        Draws bounding boxes, labels, and track IDs for all detections.
        
        Args:
            frame: The current video frame.
            detections: List of detection dictionaries.
            
        Returns:
            The annotated frame.
        """
        for det in detections:
            x1, y1, x2, y2 = det['X1'], det['Y1'], det['X2'], det['Y2']
            class_id = det.get('ClassID', 0)
            class_name = det['Class']
            conf = det['Confidence']
            track_id = det.get('TrackID', None)
            
            color = self._get_color(class_id)
            
            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            
            # Prepare label text based on config
            label_parts = []
            if track_id is not None and self.config.show_ids:
                label_parts.append(f"ID:{track_id}")
            if self.config.show_labels:
                label_parts.append(class_name)
            if self.config.show_confidence:
                label_parts.append(f"{conf:.2f}")
                
            label_text = " | ".join(label_parts)
            
            # Draw label background and text
            if label_text:
                (text_width, text_height), _ = cv2.getTextSize(label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
                cv2.rectangle(frame, (x1, y1 - 20), (x1 + text_width, y1), color, -1)
                cv2.putText(frame, label_text, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                
        return frame

    def draw_stats(self, frame: Any, fps: float, class_counts: Dict[str, int], resolution: Tuple[int, int], model_info: str) -> Any:
        """
        Draws global statistics like FPS, Timestamp, Model Info, and Object Counts.
        """
        width, height = resolution
        y_offset = 30
        
        # Model Info & Resolution
        cv2.putText(frame, f"Model: {model_info} | Res: {width}x{height}", (10, y_offset), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        y_offset += 30

        # FPS
        if self.config.show_fps:
            cv2.putText(frame, f"FPS: {fps:.1f}", (10, y_offset), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            y_offset += 30

        # Timestamp
        if self.config.show_timestamp:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cv2.putText(frame, f"Time: {timestamp}", (10, y_offset), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            y_offset += 30

        # Object Counts
        if self.config.show_counts:
            total_objects = sum(class_counts.values())
            cv2.putText(frame, f"Total Objects: {total_objects}", (10, y_offset), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 255), 2)
            y_offset += 30
            
            for cls, count in class_counts.items():
                cv2.putText(frame, f" - {cls}: {count}", (10, y_offset), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                y_offset += 25
                
        return frame
