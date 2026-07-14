"""
Logging configuration for the application.
"""

import logging
from pathlib import Path
import colorlog

def setup_logger(name: str = "ObjectTracker", log_dir: str = "logs", log_file: str = "tracking.log") -> logging.Logger:
    """
    Sets up a logger that outputs to both the console (with colors) and a file.
    
    Args:
        name: Name of the logger.
        log_dir: Directory to store log files.
        log_file: Name of the log file.
        
    Returns:
        Configured logger instance.
    """
    # Create logs directory if it doesn't exist
    Path(log_dir).mkdir(parents=True, exist_ok=True)
    log_path = Path(log_dir) / log_file

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Avoid adding multiple handlers if setup is called multiple times
    if logger.handlers:
        return logger

    # Console Handler (Colorized)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    color_formatter = colorlog.ColoredFormatter(
        "%(log_color)s%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        log_colors={
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'bold_red',
        }
    )
    console_handler.setFormatter(color_formatter)

    # File Handler
    file_handler = logging.FileHandler(log_path, mode='a', encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(file_formatter)

    # Add handlers to the logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
