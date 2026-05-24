import pyautogui
from config.settings import SCREEN_WIDTH, SCREEN_HEIGHT

class CursorController:
    def __init__(self):
        pyautogui.FAILSAFE = False

    def update(self, pos, blink, click_enabled=True):
        sx, sy = pos
        x = int(sx * SCREEN_WIDTH)
        y = int(sy * SCREEN_HEIGHT)

        x = max(0, min(SCREEN_WIDTH - 1, x))
        y = max(0, min(SCREEN_HEIGHT - 1, y))

        pyautogui.moveTo(x, y, duration=0.05)

        if blink and click_enabled:
            print("CLICK!!!")
            pyautogui.click()
