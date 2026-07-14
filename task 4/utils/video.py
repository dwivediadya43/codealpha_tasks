"""
Video processing utilities for handling webcam, video files, and video saving.
"""

import cv2
from pathlib import Path
from typing import Tuple, Optional, Any

class VideoHandler:
    """Manages video capture and recording."""
    
    def __init__(self, source: str):
        """
        Args:
            source: '0' for webcam, or path to a video file.
        """
        self.source = source
        self.cap = self._init_capture()
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.fps = int(self.cap.get(cv2.CAP_PROP_FPS))
        
        # Fallback for webcam FPS
        if self.fps == 0:
            self.fps = 30
            
    def _init_capture(self) -> cv2.VideoCapture:
        """Initializes the video capture object."""
        try:
            # Try to convert to int for webcam index
            source_idx = int(self.source)
            cap = cv2.VideoCapture(source_idx)
        except ValueError:
            # Treat as file path
            source_path = Path(self.source)
            if not source_path.exists():
                raise FileNotFoundError(f"Video file not found: {self.source}")
            cap = cv2.VideoCapture(str(source_path))
            
        if not cap.isOpened():
            raise RuntimeError(f"Failed to open video source: {self.source}")
            
        return cap
        
    def get_resolution(self) -> Tuple[int, int]:
        """Returns the resolution as (width, height)."""
        return self.width, self.height
        
    def read_frame(self) -> Tuple[bool, Any]:
        """Reads a single frame from the video source."""
        return self.cap.read()
        
    def release(self) -> None:
        """Releases the video capture resource."""
        if self.cap:
            self.cap.release()

class VideoRecorder:
    """Manages saving processed frames to a video file."""
    
    def __init__(self, output_dir: str, filename: str, fps: int, width: int, height: int):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.filepath = self.output_dir / filename
        
        # Use mp4v codec for MP4 files
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        self.writer = cv2.VideoWriter(str(self.filepath), fourcc, fps, (width, height))
        
    def write(self, frame: Any) -> None:
        """Writes a frame to the output video."""
        if self.writer:
            self.writer.write(frame)
            
    def release(self) -> None:
        """Releases the video writer resource."""
        if self.writer:
            self.writer.release()
