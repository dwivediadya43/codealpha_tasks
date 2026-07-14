"""
Utility for tracking Frames Per Second (FPS).
"""

import time
import collections

class FPSCounter:
    """Calculates and smooths the Frames Per Second."""
    
    def __init__(self, smoothing_window: int = 30):
        """
        Args:
            smoothing_window: Number of recent frame times to average over.
        """
        self.frame_times = collections.deque(maxlen=smoothing_window)
        self.last_time = time.time()
        self.fps = 0.0

    def update(self) -> float:
        """
        Call this method once per frame to update the FPS.
        
        Returns:
            The current calculated FPS.
        """
        current_time = time.time()
        delta_time = current_time - self.last_time
        
        # Avoid division by zero
        if delta_time > 0:
            self.frame_times.append(delta_time)
            
        self.last_time = current_time
        
        if len(self.frame_times) > 0:
            avg_time = sum(self.frame_times) / len(self.frame_times)
            self.fps = 1.0 / avg_time
            
        return self.fps
