"""
Hero Component
CodeAlpha - Object Detection and Tracking
"""

import streamlit as st


def render_hero():
    """
    Display Hero Section.
    """

    st.markdown(
        """
<div style="
padding:35px;
border-radius:18px;
background:linear-gradient(135deg,#2563EB,#7C3AED);
color:white;
text-align:center;
margin-bottom:25px;
">

<h1>🎯 AI Object Detection & Tracking</h1>

<p style="font-size:18px;">
Detect and Track Objects in Images & Videos using
YOLOv8 and ByteTrack
</p>

</div>
""",
        unsafe_allow_html=True,
    )