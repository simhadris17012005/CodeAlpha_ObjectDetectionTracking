"""
YOLO Object Detection & Tracking
CodeAlpha - Object Detection and Tracking
"""

from pathlib import Path

import cv2
from ultralytics import YOLO

from utils.config import (
    MODEL_NAME,
    MODELS_DIR,
    CONFIDENCE_THRESHOLD,
    IOU_THRESHOLD,
    ENABLE_TRACKING,
)


class ObjectDetector:
    """
    YOLOv8 Object Detector
    """

    def __init__(self):

        self.model_path = MODELS_DIR / MODEL_NAME

        self.model = YOLO(str(self.model_path))

    # -------------------------------------------------

    def detect_image(self, image):

        """
        Detect objects in an image.
        """

        results = self.model.predict(
            source=image,
            conf=CONFIDENCE_THRESHOLD,
            iou=IOU_THRESHOLD,
            verbose=False,
        )

        annotated_image = results[0].plot()

        return annotated_image, results

    # -------------------------------------------------

    def detect_video(self, input_video, output_video):

        """
        Detect and track objects in a video.
        """

        capture = cv2.VideoCapture(str(input_video))

        width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = capture.get(cv2.CAP_PROP_FPS)

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        writer = cv2.VideoWriter(
            str(output_video),
            fourcc,
            fps,
            (width, height),
        )

        while True:

            success, frame = capture.read()

            if not success:
                break

            if ENABLE_TRACKING:

                results = self.model.track(
                    frame,
                    persist=True,
                    tracker="bytetrack.yaml",
                    conf=CONFIDENCE_THRESHOLD,
                    iou=IOU_THRESHOLD,
                    verbose=False,
                )

            else:

                results = self.model.predict(
                    frame,
                    conf=CONFIDENCE_THRESHOLD,
                    iou=IOU_THRESHOLD,
                    verbose=False,
                )

            annotated_frame = results[0].plot()

            writer.write(annotated_frame)

        capture.release()
        writer.release()

        cv2.destroyAllWindows()

        return output_video

    # -------------------------------------------------

    def get_class_names(self):

        """
        Return available class names.
        """

        return self.model.names