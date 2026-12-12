# Autonomous Warehouse Robot Simulator

A 2D robotics simulation in Python demonstrating a **Sense-Plan-Act** loop with real-time pixel-based obstacle detection.

## How It Works
- **Sense (Computer Vision):** Captures the pixel region directly ahead of the robot from the `600x600` Pygame window using `pygame.surfarray`, converts it to BGR with NumPy and OpenCV, and thresholds gray shelf pixels `(120, 120, 120)` using `cv2.inRange` and `cv2.countNonZero`.
- **Plan (Navigation):** Steers toward the green drop-off zone when the path is clear and turns around detected shelves or window borders.
- **Act (Motion & Safety):** Updates robot position at 60 FPS with collision rollback against warehouse shelves.

## Tech Stack
- Python
- Pygame
- NumPy
- OpenCV (`opencv-python`)

## Run Locally
```bash
pip install pygame numpy opencv-python
python main.py
```

## Project Structure
- `main.py` — Simulation loop, OpenCV camera crop sensor, navigation logic, and debug overlays.
- `.gitignore` — Excludes Python cache files (`__pycache__/`, `*.pyc`).
