import time
import pyautogui
from config.settings import (
    REST_ZONE_DWELL_TIME,
    SCROLL_ZONE_DWELL_TIME,
    SCROLL_SPEED,
    ZONE_WIDTH,
    ZONE_HEIGHT,
    SCREEN_WIDTH,
    SCREEN_HEIGHT
)

class InteractionZones:
    def __init__(self):
        self.click_enabled = True

        self.rest_enter_time = None
        self.rest_armed = False
        self.rest_consumed = False
        self.rest_initialized = False

        self.scroll_enter_time = None
        self.last_scroll_time = 0
        self.scroll_interval = 0.02  # lower = smoother (try 0.015–0.03)

        self.scroll_active = False
        self.scroll_direction = None

        self.rest_zone = (
            SCREEN_WIDTH - ZONE_WIDTH,
            (SCREEN_HEIGHT - ZONE_HEIGHT) // 2,
            ZONE_WIDTH,
            ZONE_HEIGHT
        )

        self.scroll_zone = (
            0,
            (SCREEN_HEIGHT - ZONE_HEIGHT) // 2,
            ZONE_WIDTH,
            ZONE_HEIGHT
        )

    def _in_zone(self, x, y, zone):
        zx, zy, zw, zh = zone
        return zx <= x <= zx + zw and zy <= y <= zy + zh

    def update(self, norm_pos):
        sx, sy = norm_pos
        x = int(sx * SCREEN_WIDTH)
        y = int(sy * SCREEN_HEIGHT)
        now = time.time()

        in_rest = self._in_zone(x, y, self.rest_zone)

        # REST ZONE
        if in_rest:
            if not self.rest_initialized:
                return
            
            if not self.rest_consumed:
                if not self.rest_armed:
                    self.rest_enter_time = now
                    self.rest_armed = True
                elif now - self.rest_enter_time >= REST_ZONE_DWELL_TIME:
                    self.click_enabled = not self.click_enabled
                    self.rest_consumed = True
                    self.rest_armed = False
        else:
            self.rest_initialized = True
            self.rest_enter_time = None
            self.rest_armed = False
            self.rest_consumed = False

        # APPLY SCROLL
        if self.scroll_active:
            now = time.time()

            if now - self.last_scroll_time > self.scroll_interval:
                print("SCROLLING:", self.scroll_direction)
                if self.scroll_direction == "up":
                    pyautogui.keyDown('up')
                    pyautogui.keyUp('up')
                else:
                    pyautogui.keyDown('down')
                    pyautogui.keyUp('down')

                self.last_scroll_time = now

        in_scroll = self._in_zone(x, y, self.scroll_zone)

        if not self.click_enabled and in_scroll:
            zone_x, zone_y, _, zone_h = self.scroll_zone
            mid_y = zone_y + zone_h // 2

            direction = "up" if y < mid_y else "down"

            if self.scroll_enter_time is None:
                self.scroll_enter_time = now

            elif now - self.scroll_enter_time >= SCROLL_ZONE_DWELL_TIME:
                self.scroll_active = True
                self.scroll_direction = direction
        else:
            self.scroll_active = False
            self.scroll_enter_time = None

    def debug_state(self, x, y):
        return {
            "cursor_px": (x, y),
            "in_rest": self._in_zone(x, y, self.rest_zone),
            "in_scroll": self._in_zone(x, y, self.scroll_zone),
            "click_enabled": self.click_enabled,
            "direction": self.scroll_direction
        }