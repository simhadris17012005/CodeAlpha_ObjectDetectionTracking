"""
AI Object Detection & Tracking
CodeAlpha Artificial Intelligence Internship
"""

import warnings
warnings.filterwarnings("ignore")

from pathlib import Path

import streamlit as st

from detect import DetectionEngine

from utils.config import (
    APP_TITLE,
    PAGE_ICON,
    UPLOADS_DIR,
)

from utils.video_utils import save_uploaded_file

from components.sidebar import render_sidebar
from components.hero import render_hero
from components.metrics import render_metrics
from components.uploader import render_uploader
from components.results import render_results
from components.about import render_about
from components.footer import render_footer


# =====================================================
# Streamlit Configuration
# =====================================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
)

# =====================================================
# Custom CSS
# =====================================================

st.markdown(
    """
<style>

.block-container{
    padding-top:2rem;
}

.stButton>button{
    width:100%;
    border-radius:10px;
}

</style>
""",
    unsafe_allow_html=True,
)

# =====================================================
# Sidebar
# =====================================================

render_sidebar()

# =====================================================
# Hero Section
# =====================================================

render_hero()

# =====================================================
# Metrics
# =====================================================

render_metrics()

st.divider()

# =====================================================
# Upload Section
# =====================================================

uploaded_file = render_uploader()

# =====================================================
# Detection
# =====================================================

if uploaded_file is not None:

    upload_path = UPLOADS_DIR / uploaded_file.name

    save_uploaded_file(
        uploaded_file,
        upload_path,
    )

    st.success("✅ File Uploaded Successfully")

    if st.button(
        "🚀 Start Detection",
        use_container_width=True,
    ):

        with st.spinner("Running AI Detection..."):

            detector = DetectionEngine()

            result = detector.process(upload_path)

        st.balloons()

        render_results(
            result["output"],
            result["type"],
        )

st.divider()

# =====================================================
# About
# =====================================================

render_about()

# =====================================================
# Footer
# =====================================================

render_footer()