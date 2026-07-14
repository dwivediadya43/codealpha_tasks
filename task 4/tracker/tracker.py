"""
Tracker module managing object tracking configuration.
Using YOLOv8's built-in tracking capabilities.
"""

from typing import Any, List, Dict
from detector.detector import Detector

class Tracker:
    """Manages tracking using the underlying detector."""
    
    def __init__(self, tracker_type: str = "bytetrack"):
        """
        Args:
            tracker_type: 'bytetrack' or 'botsort'
        """
        # Map simple names to ultralytics yaml configs
        if tracker_type.lower() == "botsort":
            self.tracker_yaml = "botsort.yaml"
        else:
            self.tracker_yaml = "bytetrack.yaml"
            
    def track(self, frame: Any, detector: Detector) -> List[Dict[str, Any]]:
        """
        Performs detection and tracking on the given frame.
        
        Args:
            frame: The image frame.
            detector: The instantiated Detector object.
            
        Returns:
            List of detection dictionaries with TrackIDs.
        """
        # Delegate the actual tracking inference to the YOLO detector
        return detector.detect_and_track(frame, tracker_type=self.tracker_yaml)
