"""
Video Utility Functions
CodeAlpha - Object Detection and Tracking
"""

from pathlib import Path

import cv2

from utils.config import OUTPUTS_DIR


def save_uploaded_file(uploaded_file, destination: Path) -> Path:
    """
    Save uploaded file to destination.
    """

    destination.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(destination, "wb") as file:
        file.write(uploaded_file.getbuffer())

    return destination


def get_video_properties(video_path: str):
    """
    Return video width, height, fps and frame count.
    """

    capture = cv2.VideoCapture(video_path)

    if not capture.isOpened():
        return None

    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = capture.get(cv2.CAP_PROP_FPS)
    frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))

    capture.release()

    return width, height, fps, frame_count


def create_video_writer(output_path, fps, width, height):
    """
    Create OpenCV VideoWriter.
    """

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        str(output_path),
        fourcc,
        fps,
        (width, height),
    )

    return writer


def get_output_path(filename: str):
    """
    Generate output video path.
    """

    return OUTPUTS_DIR / f"detected_{filename}"


def read_frame(capture):
    """
    Read one frame from video.
    """

    success, frame = capture.read()

    return success, frame


def release_resources(capture, writer=None):
    """
    Release OpenCV resources.
    """

    if capture is not None:
        capture.release()

    if writer is not None:
        writer.release()

    cv2.destroyAllWindows()