"""
Results Component
CodeAlpha - Object Detection and Tracking
"""

from pathlib import Path

import streamlit as st


def render_results(output_path, file_type):
    """
    Display processed output.
    """

    st.success("✅ Detection Completed Successfully!")

    if file_type == "image":

        st.image(
            str(output_path),
            use_container_width=True,
        )

    elif file_type == "video":

        video_bytes = Path(output_path).read_bytes()

        st.video(video_bytes)

    with open(output_path, "rb") as file:

        st.download_button(
            label="📥 Download Result",
            data=file,
            file_name=Path(output_path).name,
            use_container_width=True,
        )