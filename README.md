# Gesture Blur AI

A simple real-time hand gesture recognition project built with **Python**, **OpenCV**, and **MediaPipe**.

Raise a ✌️ (peace sign) in front of your webcam to enable a blur effect. Remove the gesture to return to the normal camera view.

## Features

- 🎥 Real-time webcam processing
- ✋ Hand tracking using MediaPipe
- ✌️ Peace gesture detection
- 🌫️ Gaussian blur effect
- ⚡ Runs locally with no model training required

## Demo

> Add a GIF later.

```
assets/demo.gif
```

## Screenshot

> Add a screenshot later.

```
screenshots/preview.png
```

## Tech Stack

- Python 3.12+
- OpenCV
- MediaPipe
- NumPy

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/gesture-blur-ai.git

cd gesture-blur-ai
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it.

Linux/macOS

```bash
source venv/bin/activate
```

Windows

```powershell
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python main.py
```

## Controls

| Gesture | Action |
|---------|--------|
| ✌️ Peace | Enable Blur |
| Other | Disable Blur |
| Q | Quit |

## How It Works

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

## Future Improvements

- Background Blur
- Face-only Blur
- Multiple Gesture Support
- Virtual Background
- Cartoon Filter
- Beauty Filter
- Gesture-controlled Effects
- TikTok-style Filters
- OBS Virtual Camera Support

## Contributing

Pull requests are welcome.

Feel free to open an issue for bugs or feature requests.

## License

MIT License