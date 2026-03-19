# 🦖 Chrome Dino Bot (Dark Mode)

A Python-based automation bot for the classic Google Chrome Dinosaur game. This bot uses real-time screen capturing and pixel intensity analysis to detect obstacles and perform actions (jump or duck).

## 🚀 How It Works
Unlike complex AI models, this bot uses a **Lightweight Pixel Sensing** approach:
- **Screen Grabbing**: Uses `Pillow` to capture specific small regions (bounding boxes) in front of the dinosaur.
- **Grayscale Analysis**: Converts the captured area to grayscale to simplify data.
- **Numpy Summation**: Calculates the sum of pixel intensities. In Dark Mode, an obstacle (cactus/bird) increases the total sum of the pixels in the box.
- **Threshold Trigger**: When the pixel sum exceeds a calibrated threshold, `PyAutoGUI` simulates a keypress (`space` to jump or `down` to duck).



## 🛠️ Requirements
- Python 3.x
- `pyautogui` (for keyboard simulation)
- `numpy` (for fast mathematical operations)
- `pillow` (for screen capturing)