"""
Sidebar Component
CodeAlpha - Object Detection and Tracking
"""

import streamlit as st

from utils.config import (
    MODEL_NAME,
    CONFIDENCE_THRESHOLD,
    IOU_THRESHOLD,
)


def render_sidebar():
    """
    Render application sidebar.
    """

    with st.sidebar:

        st.title("🎯 AI Detector")

        st.markdown("---")

        st.success("Application Status")

        st.info("🟢 Ready")

        st.markdown("---")

        st.subheader("🤖 Model")

        st.write(f"**Model:** {MODEL_NAME}")
        st.write("**Framework:** YOLOv8")
        st.write("**Tracker:** ByteTrack")

        st.markdown("---")

        st.subheader("⚙ Detection Settings")

        st.write(f"Confidence : **{CONFIDENCE_THRESHOLD}**")
        st.write(f"IoU : **{IOU_THRESHOLD}**")

        st.markdown("---")

        st.subheader("📂 Supported Formats")

        st.write("🖼 JPG")
        st.write("🖼 JPEG")
        st.write("🖼 PNG")
        st.write("🎥 MP4")
        st.write("🎥 AVI")
        st.write("🎥 MOV")
        st.write("🎥 MKV")

        st.markdown("---")

        st.subheader("📌 Features")

        st.write("✅ Object Detection")
        st.write("✅ Object Tracking")
        st.write("✅ Image Processing")
        st.write("✅ Video Processing")

        st.markdown("---")

        if st.button("🔄 Refresh App", use_container_width=True):
            st.rerun()