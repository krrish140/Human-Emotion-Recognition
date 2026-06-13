<<<<<<< HEAD
# Human Emotion Recognition System

A facial emotion recognition demo using OpenCV, TensorFlow, and the `fer` library.

## Features

- Detect emotions on static images
- Real-time webcam emotion recognition
- Simple Tkinter GUI for image and webcam workflows
- Annotated faces with emotion labels and confidence scores

## Requirements

- Python 3.10+
- OpenCV
- TensorFlow
- FER
- MTCNN
- Pillow

## Installation

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Install as an application

```bash
pip install -e .
```

This makes the `emotion-detector` and `emotion-detector-gui` commands available on your PATH.

## Usage

### CLI

Detect emotions in an image:

```bash
python -m src.cli image path/to/image.jpg
```

Use the default image mode without the subcommand:

```bash
python -m src.cli path/to/image.jpg
```

Run webcam detection:

```bash
python -m src.cli webcam
```

Launch the GUI:

```bash
python -m src.cli gui
```

### Direct package entrypoint

```bash
python -m src
```

### GUI

Open the desktop application:

```powershell
python -m src.cli gui
```

## Controls

- `q` to quit webcam mode
- `s` to save a snapshot image in webcam mode

## Project layout

- `src/emotion_detector.py` — detection wrapper
- `src/cli.py` — command-line interface
- `src/webcam_demo.py` — webcam demo
- `src/ui.py` — Tkinter desktop GUI

## Notes

If dependencies are missing, install them with:

```bash
pip install -r requirements.txt
```
