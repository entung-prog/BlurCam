# Blur Cam

A simple real-time hand gesture recognition project built with **Python**, **OpenCV**, and **MediaPipe**.

Raise a ✌️ (peace sign) in front of your webcam to enable a blur effect. Remove the gesture to return to the normal camera view.

---

# Features

* 🎥 Real-time webcam processing
* ✋ Hand tracking using MediaPipe
* ✌️ Peace gesture detection
* 🌫️ Gaussian blur effect
* ⚡ Runs locally with no model training required

---

# Screenshot

> Add two screenshots inside the `screenshots` folder.

```
screenshots/
├── blur.png
└── no_blur.png
```

---

# Tech Stack

* Python **3.11** (Recommended)
* OpenCV
* MediaPipe (Solutions API)
* NumPy

---

# Compatibility

This project uses the **MediaPipe Solutions API** (`mp.solutions.hands`).

### Recommended Environment

| Software  | Version |
| --------- | ------- |
| Python    | 3.11.x  |
| MediaPipe | 0.10.x  |
| OpenCV    | 4.x     |
| NumPy     | 2.x     |

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/blurcam.git

cd blurcam
```

## 2. Create Virtual Environment

> **Important:** Use **Python 3.11**.

```bash
py -3.11 -m venv venv
```

Linux/macOS

```bash
python3.11 -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```powershell
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Run

```bash
python main.py
```

---

# Controls

| Gesture  | Action       |
| -------- | ------------ |
| ✌️ Peace | Enable Blur  |
| Other    | Disable Blur |
| Q        | Quit         |

---

# How It Works

```
Webcam
   │
   ▼
OpenCV
   │
   ▼
MediaPipe Hands
   │
   ▼
Detect Finger Landmarks
   │
   ▼
Recognize Gesture
   │
   ▼
Apply Gaussian Blur
```

MediaPipe detects 21 hand landmarks in real time.

The application checks which fingers are extended.

When the detected gesture matches a peace sign, a Gaussian blur is applied to the video stream.

---

# Known Issues

## AttributeError: module 'mediapipe' has no attribute 'solutions'

If you encounter the following error:

```text
AttributeError: module 'mediapipe' has no attribute 'solutions'
```

you are most likely using a newer MediaPipe build that only provides the **Tasks API**.

This project is built using the **MediaPipe Solutions API**, therefore `mp.solutions.hands` is required.

### Recommended Solution

Use **Python 3.11** and install the project dependencies inside a fresh virtual environment.

Verify the installation:

```bash
python -c "import mediapipe as mp; print(mp.__version__); print(hasattr(mp,'solutions'))"
```

Expected output:

```text
0.10.x
True
```

If the output is:

```text
False
```

you are likely using an unsupported MediaPipe build or an incompatible Python version.

---

## Python 3.14 Users

Python 3.14 may install a newer MediaPipe package that exposes only the **Tasks API**.

Since this project depends on `mp.solutions.hands`, **Python 3.11 is strongly recommended**.

---

# Future Improvements

* Background Blur
* Face-only Blur
* Multiple Gesture Support
* Virtual Background
* Cartoon Filter
* Beauty Filter
* Gesture-controlled Effects
* TikTok-style Filters
* OBS Virtual Camera Support

---

# Contributing

Pull requests are welcome.

Feel free to open an issue for bugs, suggestions, or feature requests.

---

# License

This project is licensed under the **MIT License**.
