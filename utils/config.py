"""
Project Configuration
CodeAlpha - Object Detection and Tracking
"""

from pathlib import Path

# ======================================================
# Project Directories
# ======================================================

BASE_DIR = Path(__file__).resolve().parent.parent

ASSETS_DIR = BASE_DIR / "assets"
MODELS_DIR = BASE_DIR / "models"
UPLOADS_DIR = BASE_DIR / "uploads"
OUTPUTS_DIR = BASE_DIR / "outputs"

# ======================================================
# YOLO Model
# ======================================================

MODEL_NAME = "yolov8n.pt"
MODEL_PATH = MODELS_DIR / MODEL_NAME

# ======================================================
# Detection Settings
# ======================================================

CONFIDENCE_THRESHOLD = 0.50
IOU_THRESHOLD = 0.45

# ======================================================
# Tracking Settings
# ======================================================

ENABLE_TRACKING = True

# ======================================================
# Supported File Types
# ======================================================

IMAGE_EXTENSIONS = [
    ".jpg",
    ".jpeg",
    ".png",
]

VIDEO_EXTENSIONS = [
    ".mp4",
    ".avi",
    ".mov",
    ".mkv",
]

# ======================================================
# Streamlit
# ======================================================

APP_TITLE = "AI Object Detection & Tracking"

PAGE_ICON = "🎯"

# ======================================================
# Create Required Directories
# ======================================================

for folder in [
    ASSETS_DIR,
    MODELS_DIR,
    UPLOADS_DIR,
    OUTPUTS_DIR,
]:
    folder.mkdir(
        parents=True,
        exist_ok=True,
    )