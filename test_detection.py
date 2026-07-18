"""
Backend Test
CodeAlpha - Object Detection and Tracking
"""

from pathlib import Path

from detect import DetectionEngine

# ---------------------------------------------

TEST_IMAGE = "assets/test.jpg"

TEST_VIDEO = "assets/test.mp4"

# ---------------------------------------------

engine = DetectionEngine()

# ---------------------------------------------

if Path(TEST_IMAGE).exists():

    print("\nTesting Image Detection...\n")

    result = engine.process(TEST_IMAGE)

    print(result)

elif Path(TEST_VIDEO).exists():

    print("\nTesting Video Detection...\n")

    result = engine.process(TEST_VIDEO)

    print(result)

else:

    print("No test image or video found inside assets/")