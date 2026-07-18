"""
Detection Engine
CodeAlpha - Object Detection and Tracking
"""

from pathlib import Path

import cv2

from utils.detector import ObjectDetector
from utils.helper import (
    is_image_file,
    is_video_file,
    generate_output_filename,
)
from utils.config import (
    OUTPUTS_DIR,
)


class DetectionEngine:

    def __init__(self):

        self.detector = ObjectDetector()

    # ----------------------------------------------------------

    def process(self, file_path):

        file_path = Path(file_path)

        output_name = generate_output_filename(file_path.name)

        output_path = OUTPUTS_DIR / output_name

        # -------------------------------
        # IMAGE
        # -------------------------------

        if is_image_file(file_path.name):

            image = cv2.imread(str(file_path))

            if image is None:
                raise Exception("Unable to read image.")

            detected_image, _ = self.detector.detect_image(image)

            cv2.imwrite(
                str(output_path),
                detected_image,
            )

            return {
                "type": "image",
                "output": output_path,
            }

        # -------------------------------
        # VIDEO
        # -------------------------------

        if is_video_file(file_path.name):

            self.detector.detect_video(
                file_path,
                output_path,
            )

            return {
                "type": "video",
                "output": output_path,
            }

        raise ValueError(
            "Unsupported file format."
        )

    # ----------------------------------------------------------

    def get_classes(self):

        return self.detector.get_class_names()