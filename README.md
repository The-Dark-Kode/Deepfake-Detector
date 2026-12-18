# Deepfake Detector

An AI-powered web application for detecting potentially manipulated images and short videos using face detection and pretrained deep learning models.

> **Development status:** Initial project setup completed. The detection pipeline is under development. Predictions, model accuracy, and deployment are not yet available.

## 1. Project Overview

AI-generated faces and deepfake videos are becoming increasingly realistic. This project aims to build an application that:

- Accepts images and short videos.
- Detects and extracts faces from uploaded media.
- Classifies detected faces as **Real** or **AI-Manipulated**.
- Displays prediction confidence scores.
- Analyses multiple video frames to produce an overall result.

We will use pretrained models rather than training massive Vision Transformers from scratch.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Image processing | OpenCV |
| Face detection | MediaPipe |
| Deep learning | PyTorch |
| Pretrained models | Hugging Face Transformers |
| Web interface | Streamlit |
| Testing | Pytest (planned) |

## 3. Project Architecture

The application is being developed as separate modules:

```text
Deepfake-Detector/
│
├── app.py
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── input_handler.py
│   ├── face_detector.py
│   ├── preprocessing.py
│   ├── model_loader.py
│   ├── predictor.py
│   └── video_analyzer.py
│
├── tests/
├── data/
├── docs/
├── .gitignore
└── README.md
```

### Module Responsibilities

- `app.py`: Streamlit application entry point.
- `input_handler.py`: Validates uploaded images and videos.
- `face_detector.py`: Detects faces in images and video frames.
- `preprocessing.py`: Prepares detected faces for model inference.
- `model_loader.py`: Loads the selected pretrained model.
- `predictor.py`: Performs Real/Fake classification.
- `video_analyzer.py`: Processes video frames and aggregates predictions.
- `tests/`: Contains automated tests.

## 4. Installation and Setup

### Prerequisites

- Python 3.14 (the current development environment has been tested with Python 3.14.3).
- Git.
- VS Code or another Python IDE.

### Clone the repository

```bash
git clone https://github.com/The-Dark-Kode/Deepfake-Detector.git
cd Deepfake-Detector
```

### Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

## 5. Development Roadmap

### Week 1 — Computer Vision and ML Foundations

- Understand image representation and tensors.
- Learn the fundamentals of CNNs and Vision Transformers.
- Process images and extract frames from videos using OpenCV.
- Detect and crop faces using MediaPipe.

**Milestone:** A working face extraction pipeline.

### Week 2 — Pretrained Deepfake Detector

- Evaluate and select a suitable pretrained deepfake classification model.
- Load the model using PyTorch and Hugging Face.
- Implement image preprocessing and classification.
- Build the image-upload interface.

**Milestone:** Image-based Real/Fake classification.

### Week 3 — Video Analysis and Evaluation

- Sample frames from uploaded videos.
- Detect and classify faces across frames.
- Aggregate frame-level predictions.
- Evaluate performance on a small public benchmark subset.
- Analyse accuracy and false positives.

**Milestone:** Video analysis and an evaluation report.

### Week 4 — Deployment and Documentation

- Polish the application.
- Deploy using Hugging Face Spaces or Streamlit Community Cloud.
- Document the complete architecture and implementation.
- Record a two-minute demonstration.

**Milestone:** A documented and deployed application.

## 6. Learning Resources

- [3Blue1Brown — Neural Networks](https://www.3blue1brown.com/topics/neural-networks)
- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [Hugging Face Documentation](https://huggingface.co/docs)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [MediaPipe Documentation](https://ai.google.dev/edge/mediapipe/solutions/vision/face_detector)

## 7. Deliverables

- [ ] End-to-end face extraction and classification pipeline for images.
- [ ] Video processing and frame-level prediction aggregation.
- [ ] Evaluation report with accuracy and confusion matrix.
- [ ] Deployed Streamlit application.
- [ ] Complete GitHub documentation.
- [ ] Two-minute project demonstration.

## 8. Important Notes

- Model selection and performance evaluation will be documented after experimentation.
- Predictions are model estimates, not definitive proof that media is authentic or manipulated.
- Datasets, large model weights, virtual environments, and private credentials must not be committed to Git.
- Follow the repository's contribution guidelines when submitting changes.

---

**Project:** Deepfake Detector
**Development approach:** Modular, testable, and incremental.
