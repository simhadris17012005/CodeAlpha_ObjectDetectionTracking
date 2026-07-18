"""
Uploader Component
CodeAlpha - Object Detection and Tracking
"""

import streamlit as st


def render_uploader():
    """
    Render file uploader.
    """

    uploaded_file = st.file_uploader(
        "📤 Upload an Image or Video",
        type=[
            "jpg",
            "jpeg",
            "png",
            "mp4",
            "avi",
            "mov",
            "mkv",
        ],
        help="Supported formats: JPG, PNG, MP4, AVI, MOV, MKV",
    )

    return uploaded_file