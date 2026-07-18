"""
Footer Component
CodeAlpha - Object Detection and Tracking
"""

import streamlit as st


def render_footer():
    """
    Display application footer.
    """

    st.markdown("---")

    st.markdown(
        """
<div style="text-align:center; color:gray; padding:20px;">

<h4>🎯 AI Object Detection & Tracking</h4>

<p>
Built using <b>YOLOv8</b>, <b>OpenCV</b>,
<b>ByteTrack</b>, and <b>Streamlit</b>.
</p>

<p>
Developed as part of the
<b>CodeAlpha Artificial Intelligence Internship</b>.
</p>

<p style="font-size:14px;">
© 2026 Simhadri. All Rights Reserved.
</p>

</div>
""",
        unsafe_allow_html=True,
    )