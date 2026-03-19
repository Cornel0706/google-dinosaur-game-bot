import pyautogui
import numpy as np
from PIL import ImageGrab, ImageOps
import time


BBOX_JUMP = (252, 411, 320, 451)  
BBOX_DIVE = (252, 375, 320, 400)  
THRESHOLD = 1500                  

def start_bot():
    print("Botul pornește în 3 secunde... Mergi la joc!")
    time.sleep(3)
    pyautogui.press('space')
    
    try:
        while True:
            img_jump = ImageOps.grayscale(ImageGrab.grab(BBOX_JUMP))
            img_dive = ImageOps.grayscale(ImageGrab.grab(BBOX_DIVE))
            
            val_jump = np.array(img_jump).sum()
            val_dive = np.array(img_dive).sum()

            if val_jump > THRESHOLD:
                pyautogui.press('space')
                print("跳 JUMP!")
                time.sleep(0.1) 
            
            elif val_dive > THRESHOLD:
                print("↓ DIVE!")
                pyautogui.keyDown('down')
                time.sleep(0.4)
                pyautogui.keyUp('down')

    except KeyboardInterrupt:
        print("\nBot stoped by user.")

if __name__ == "__main__":
    start_bot()