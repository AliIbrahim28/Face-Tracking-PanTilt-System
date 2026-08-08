# AI-Based Face Tracking Pan-Tilt Camera

## Overview
This project is a real-time AI-based Face Tracking Pan-Tilt Camera System developed as a first-semester university project at Ghulam Ishaq Khan Institute of Sciences and Technology. It combines Computer Vision, Artificial Intelligence, and Embedded Systems to automatically detect and track a human face.

The system captures live video from an Android phone connected to a computer through a **USB cable** using **DroidCam OBS**. A pre-trained OpenCV Deep Neural Network (DNN) detects the face, and the detected position is sent to an Arduino Nano 33 BLE, which controls two servo motors to keep the camera centered on the detected face.

Although this project is a student prototype, it demonstrates the core concepts used in intelligent surveillance, security, and robotics systems.

---

## Features
- Real-time human face detection
- Automatic pan and tilt camera movement
- Smooth servo motor control
- USB camera input using DroidCam OBS
- Arduino serial communication
- Low-latency tracking

---

## Hardware Used
- Arduino Nano 33 BLE
- 2 × Servo Motors
- Android Smartphone
- USB Cable
- Pan-Tilt Camera Mount
- Jumper Wires
- Breadboard
- Laptop/PC

---

## Software Used
- Python 3
- OpenCV
- NumPy
- PySerial
- Arduino IDE
- VS Code
- DroidCam OBS

---

## AI Model Used
This project uses OpenCV's pre-trained Deep Learning face detector.

**Note:** The model files (`deploy.prototxt` and `res10_300x300_ssd_iter_140000.caffemodel`) are **NOT included** in this repository. Please download them directly from the official OpenCV sources below and place them inside the `Python/` folder before running the script:

- `deploy.prototxt`:
  https://github.com/opencv/opencv/blob/master/samples/dnn/face_detector/deploy.prototxt

- `res10_300x300_ssd_iter_140000.caffemodel`:
  https://github.com/opencv/opencv_3rdparty/raw/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel

These files define the network architecture and the trained weights used for real-time face detection. The model was developed by the OpenCV community and is used only for inference in this project.

---

## How the System Works
1. The Android phone is connected to the computer using a USB cable.
2. DroidCam OBS streams the camera as a USB webcam.
3. Python captures the live video.
4. OpenCV processes each frame.
5. The DNN detects the human face.
6. The face coordinates are converted into pan and tilt angles.
7. Python sends these angles to the Arduino Nano 33 BLE.
8. The Arduino controls two servo motors to keep the camera centered on the detected face.

---

## Folder Structure
Face-Tracking-PanTilt-System/
│
├── Arduino/
│ └── FaceTrackingServo.ino
│
├── Python/
│ ├── face_detect.py
│ ├── requirements.txt
│ └── (deploy.prototxt and .caffemodel — download separately, see AI Model Used section)
│
├── Images/
│ ├── hardware.jpg
│ ├── tracking_demo.png
│
├── README.md


---

## Installation
1. Clone the repository

https://github.com/AliIbrahim28/Face-Tracking-PanTilt-System

2. Install the required Python packages

pip install opencv-python numpy pyserial

3. Download `deploy.prototxt` and `res10_300x300_ssd_iter_140000.caffemodel` (see **AI Model Used** section above) and place them in the `Python/` folder.
4. Connect the Arduino.
5. Connect the Android phone through USB and start DroidCam OBS.
6. Update the COM port in the Python code if necessary.
7. Run the Python program.

---

## Applications
- Smart Surveillance
- Security Monitoring
- Defense System Prototype
- Robotics
- Human Tracking
- Smart Camera Systems
- AI Learning Projects

---

## Future Improvements
- Face Recognition
- Multiple Face Tracking
- Automatic Person Identification
- Wireless Communication
- Higher Accuracy Tracking

---

## Acknowledgements
This project uses OpenCV's pre-trained ResNet-10 SSD Face Detection model (`deploy.prototxt` and `res10_300x300_ssd_iter_140000.caffemodel`). These model files were developed by the OpenCV community and are used for educational purposes in this project.

---

## Authors
- Ali Ibrahim
- Riyan Ahmed

First Semester AI Project