"""
Helper Functions
CodeAlpha - Object Detection and Tracking
"""

from datetime import datetime
from pathlib import Path

from utils.config import (
    IMAGE_EXTENSIONS,
    VIDEO_EXTENSIONS,
)


def is_image_file(filename: str) -> bool:
    """
    Check whether the uploaded file is an image.
    """

    return Path(filename).suffix.lower() in IMAGE_EXTENSIONS


def is_video_file(filename: str) -> bool:
    """
    Check whether the uploaded file is a video.
    """

    return Path(filename).suffix.lower() in VIDEO_EXTENSIONS


def generate_output_filename(filename: str) -> str:
    """
    Generate a unique output filename.
    """

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    extension = Path(filename).suffix

    return f"detected_{timestamp}{extension}"


def get_current_timestamp() -> str:
    """
    Return current date and time.
    """

    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def format_file_size(size_bytes: int) -> str:
    """
    Convert bytes into human-readable format.
    """

    if size_bytes < 1024:
        return f"{size_bytes} Bytes"

    if size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.2f} KB"

    if size_bytes < 1024 ** 3:
        return f"{size_bytes / (1024 ** 2):.2f} MB"

    return f"{size_bytes / (1024 ** 3):.2f} GB"