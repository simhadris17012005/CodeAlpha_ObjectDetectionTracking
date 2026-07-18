# 🚀 AI Object Detection & Tracking using YOLOv8

![Python](https://img.shields.io/badge/Python-3.13-blue)
![YOLOv8](https://img.shields.io/badge/Model-YOLOv8-green)
![OpenCV](https://img.shields.io/badge/Library-OpenCV-red)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-orange)
![AI](https://img.shields.io/badge/Technology-Artificial%20Intelligence-brightgreen)
![Computer Vision](https://img.shields.io/badge/Domain-Computer%20Vision-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)

An AI-powered **Object Detection & Tracking** application built using **YOLOv8**, **OpenCV**, and **Streamlit**. The application detects multiple objects in images and videos while providing real-time object tracking with an interactive web interface.

Developed using **Python, Ultralytics YOLOv8, OpenCV, NumPy, and Streamlit** to demonstrate Artificial Intelligence, Computer Vision, Deep Learning, and Object Tracking.

---

# 📌 Project Overview

Object Detection is one of the most important applications of Computer Vision. This project utilizes the **YOLOv8** deep learning model to accurately detect multiple objects from images and videos.

The application also supports **object tracking**, allowing detected objects to be tracked across video frames using YOLO's built-in tracking capabilities.

Users can upload images or videos through the Streamlit dashboard, perform detection or tracking, visualize results, and download processed outputs.

---

# 🎯 Project Objectives

- Build an AI-powered Object Detection system
- Detect multiple objects in images and videos
- Perform real-time object tracking
- Develop an interactive Streamlit dashboard
- Demonstrate Computer Vision using YOLOv8

---

# ✨ Features

✅ Image Object Detection

✅ Video Object Detection

✅ Real-time Object Tracking

✅ YOLOv8 Deep Learning Model

✅ Interactive Streamlit Dashboard

✅ Upload Images & Videos

✅ Download Processed Results

✅ Detection Metrics

✅ Professional User Interface

✅ Error Handling

---

# 🛠 Technology Stack

## Programming Language

- Python 3.13

## Frameworks

- Streamlit
- Ultralytics YOLOv8

## Libraries

- OpenCV
- NumPy
- Pillow
- Ultralytics

## Development Tools

- VS Code
- Git
- GitHub

---

# 🧠 Concepts Implemented

- Artificial Intelligence
- Computer Vision
- Deep Learning
- Object Detection
- Object Tracking
- YOLOv8
- Bounding Box Detection
- Image Processing
- Video Processing
- Streamlit Web Applications

---

# 📂 Project Structure

```text
CodeAlpha_ObjectDetectionTracking/

│
├── app.py                         # Streamlit Main Application
├── detect.py                      # Detection Engine
├── test_detection.py              # Backend Testing
│
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── .env
│
├── models/
│   └── yolov8n.pt
│
├── assets/
│   ├── home_page.png
│   ├── detection_demo.png
│   ├── tracking_demo.png
│   ├── test.jpg
│   └── test.mp4
│
├── uploads/
│   └── .gitkeep
│
├── outputs/
│   └── .gitkeep
│
├── utils/
│   ├── __init__.py
│   ├── config.py
│   ├── helper.py
│   ├── video_utils.py
│   └── detector.py
│
├── components/
│   ├── __init__.py
│   ├── sidebar.py
│   ├── hero.py
│   ├── uploader.py
│   ├── results.py
│   ├── metrics.py
│   ├── about.py
│   └── footer.py
│
└── clean_env/
```

---

# ⚙ Installation & Setup

Follow these steps to run the project locally.

## 1. Clone Repository

```bash
git clone https://github.com/simhadris17012005/CodeAlpha_ObjectDetectionTracking.git
```

---

## 2. Navigate to Project Directory

```bash
cd CodeAlpha_ObjectDetectionTracking
```

---

## 3. Create Virtual Environment

```bash
python -m venv clean_env
```

---

## 4. Activate Virtual Environment

### Windows

```bash
clean_env\Scripts\activate
```

---

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Application

```bash
streamlit run app.py
```

The application will automatically open in your default browser.

---

# 🔄 Application Workflow

```text
Input Image / Video

        ↓

Load YOLOv8 Model

        ↓

Object Detection

        ↓

Object Tracking

        ↓

Draw Bounding Boxes

        ↓

Display Results

        ↓

Download Output
```

---

# 📸 Application Screenshots

## 🏠 Home Page

![Home Page](assets/home_page3.png)

---

## 🖼 Object Detection

![Detection](assets/detection_demo.png)

---

## 🎥 Object Tracking

![Tracking](assets/tracking_demo.png)

---

# 📁 Example Output

Image Output

```text
detected_image.jpg
```

Video Output

```text
tracked_video.mp4
```

Objects

```text
Person
Car
Bicycle
Bus
Dog
Cat
Truck
Motorcycle
...
```

---

# 🔐 Error Handling

The application handles:

- Missing YOLO model
- Unsupported file formats
- Invalid uploads
- Video processing errors
- File saving issues
- Streamlit runtime exceptions

---

# 🚀 Future Enhancements

Future improvements planned:

- 🎯 Custom YOLO Model Support
- 🎥 Live Webcam Detection
- 🚦 Traffic Analytics
- 😊 Face Detection & Recognition
- 📊 Detection Statistics Dashboard
- ☁ Cloud Deployment
- ⚡ GPU Optimization
- 📱 Mobile Responsive Interface

---

# 📦 Requirements

Main dependencies:

```text
ultralytics
opencv-python
numpy
pillow
streamlit
```

Install using:

```bash
pip install -r requirements.txt
```

---

# 🧪 Testing

The application was tested for:

✅ YOLO Model Loading

✅ Image Detection

✅ Video Detection

✅ Object Tracking

✅ Streamlit Interface

✅ File Upload

✅ Download Functionality

---

# 📤 Deployment

Possible deployment platforms:

- Streamlit Community Cloud
- AWS
- Google Cloud
- Azure
- Render

---

# 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Artificial Intelligence
- Computer Vision
- Deep Learning
- YOLOv8 Object Detection
- Object Tracking
- Image Processing
- Video Processing
- Streamlit Dashboard Development
- Professional GitHub Project Management

---

# 👨‍💻 Author

**Simhadri Bhukya**

B.Tech Computer Science Engineering

Developed as part of the **CodeAlpha Artificial Intelligence Internship**.

---

# 📄 License

This project is licensed under the MIT License.

---

# ⭐ Acknowledgements

- Ultralytics YOLOv8
- OpenCV
- Streamlit Community
- NumPy
- CodeAlpha

---

## 🌐 Live Demo

Coming Soon 🚀

⭐ If you find this project useful, consider giving it a **Star ⭐** on GitHub.