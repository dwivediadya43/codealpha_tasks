"""
Settings module for loading configuration from YAML.
"""

import yaml
from pathlib import Path
from dataclasses import dataclass
from typing import Optional, List, Dict, Any

@dataclass
class ModelConfig:
    name: str
    confidence: float
    iou: float
    imgsz: int
    device: str
    half: bool
    classes: Optional[List[int]]

@dataclass
class TrackerConfig:
    type: str

@dataclass
class VisualizationConfig:
    show_fps: bool
    show_timestamp: bool
    show_labels: bool
    show_confidence: bool
    show_ids: bool
    show_counts: bool

@dataclass
class OutputConfig:
    save_video: bool
    fps: int

class Settings:
    """Manages application settings loaded from a YAML file."""
    
    def __init__(self, config_path: str = "config/config.yaml"):
        self.config_path = Path(config_path)
        self.raw_config = self._load_yaml()
        
        # Initialize sections
        self.model = self._parse_model()
        self.tracker = self._parse_tracker()
        self.viz = self._parse_viz()
        self.output = self._parse_output()
        
    def _load_yaml(self) -> Dict[str, Any]:
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found at {self.config_path}")
        with open(self.config_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}

    def _parse_model(self) -> ModelConfig:
        data = self.raw_config.get("model", {})

        return ModelConfig(
        name=data.get("name", "yolov8n.pt"),
        confidence=data.get("confidence", 0.25),
        iou=data.get("iou", 0.7),
        imgsz=data.get("imgsz", 640),
        device=data.get("device", "auto"),
        half=data.get("half", False),
        classes=data.get("classes", None),
    )

    def _parse_tracker(self) -> TrackerConfig:
        data = self.raw_config.get("tracker", {})
        return TrackerConfig(
            type=data.get("type", "bytetrack")
        )

    def _parse_viz(self) -> VisualizationConfig:
        data = self.raw_config.get("visualization", {})
        return VisualizationConfig(
            show_fps=data.get("show_fps", True),
            show_timestamp=data.get("show_timestamp", True),
            show_labels=data.get("show_labels", True),
            show_confidence=data.get("show_confidence", True),
            show_ids=data.get("show_ids", True),
            show_counts=data.get("show_counts", True)
        )

    def _parse_output(self) -> OutputConfig:
        data = self.raw_config.get("output", {})
        return OutputConfig(
            save_video=data.get("save_video", False),
            fps=data.get("fps", 30)
        )
