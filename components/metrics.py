"""
Metrics Component
CodeAlpha - Object Detection and Tracking
"""

import streamlit as st


def render_metrics():
    """
    Display project metrics.
    """

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Model",
            "YOLOv8",
        )

    with col2:
        st.metric(
            "Tracking",
            "ByteTrack",
        )

    with col3:
        st.metric(
            "Images",
            "Supported",
        )

    with col4:
        st.metric(
            "Videos",
            "Supported",
        )