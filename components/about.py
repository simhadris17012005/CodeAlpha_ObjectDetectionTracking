"""
About Component
CodeAlpha - Object Detection and Tracking
"""

import streamlit as st


def render_about():
    """
    Display About Project Section.
    """

    with st.expander("ℹ️ About This Project", expanded=False):

        st.markdown(
            """
## 🎯 AI Object Detection & Tracking

This application uses **YOLOv8 (You Only Look Once)** for real-time
object detection and **ByteTrack** for multi-object tracking.

The system can detect and track multiple objects in both
images and videos with high accuracy.

---

### 🚀 Features

- 🎯 Real-time Object Detection
- 🆔 Multi-Object Tracking
- 📸 Image Detection
- 🎥 Video Detection
- 📦 Bounding Boxes
- 🏷️ Class Labels
- 📥 Download Processed Output
- ⚡ Interactive Streamlit Dashboard

---

### 🛠 Technology Stack

- Python
- OpenCV
- Ultralytics YOLOv8
- ByteTrack
- NumPy
- Streamlit

---

### 📂 Workflow

Upload Image / Video

⬇

YOLOv8 Detection

⬇

ByteTrack Tracking

⬇

Bounding Box Generation

⬇

Processed Output

⬇

Download Result

---

### 📚 Supported Formats

#### Images

- JPG
- JPEG
- PNG

#### Videos

- MP4
- AVI
- MOV
- MKV

---

### 👨‍💻 Developed By

**Simhadri**

CodeAlpha Artificial Intelligence Internship

---
"""
        )