# image_processing_toolkit
# Real-Time Image Processing Toolkit

A Python + OpenCV application for real time image processing with multiple transformation modes that supports both **live webcam feed** and **static images**.

## Features

|      Mode       | Key |                  Description                    |
|-----------------|-----|-------------------------------------------------|
|    Original     |  1  |               No filter applied                 |
|  Edge Detection |  2  |             Canny edge detection                |
|  Gaussian Blur  |  3  |              Smoothing filter                   |
|    Grayscale    |  4  |             Grayscale conversion                |
|  Face Detection |  5  | Haar cascade face detection with bounding boxes |

## Requirements
pip install opencv-python

## Usage

### Webcam (real-time)
python image_processing_toolkit.py

### Static image
python image_processing_toolkit.py path/to/image.jpg

## Controls
 1 → Original
 2 → Edge Detection (Canny)
 3 → Gaussian Blur
 4 → Grayscale
 5 → Face Detection (Haar Cascade)
 Q → Quit

## Tech Stack
- **Python**
- **OpenCV 4.x**
- Haar Cascade Classifier for face detection
- Canny algorithm for edge detection
