"""
Utility for exporting detection data to a CSV file.
"""

import csv
from pathlib import Path
from typing import List, Dict, Any

class CSVLogger:
    """Logs detection bounding boxes and tracking IDs to a CSV file."""
    
    def __init__(self, output_dir: str = "output", filename: str = "detections.csv"):
        """
        Args:
            output_dir: Directory to save the CSV file.
            filename: Name of the CSV file.
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.filepath = self.output_dir / filename
        
        self.headers = ["Frame", "TrackID", "Class", "Confidence", "X1", "Y1", "X2", "Y2", "Timestamp"]
        self._init_file()
        
    def _init_file(self) -> None:
        """Initializes the CSV file with headers if it doesn't exist."""
        # Create a new file or overwrite
        with open(self.filepath, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(self.headers)
            
    def save(self, data: List[Dict[str, Any]]) -> None:
        """
        Saves a list of detection dictionaries to the CSV file.
        
        Args:
            data: List of dictionaries matching the header keys.
        """
        if not data:
            return
            
        with open(self.filepath, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=self.headers)
            for row in data:
                # Ensure all headers are present in the row, default to empty string if missing
                row_data = {header: row.get(header, "") for header in self.headers}
                writer.writerow(row_data)
