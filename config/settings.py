import pyautogui

# Screen
SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

# Cursor Movement
CURSOR_SENSITIVITY = 1.5
SMOOTHING = 5

# Blink Detection
BLINK_THRESHOLD = 0.21
BLINK_FRAMES = 2

# Camera
CAMERA_INDEX = 0

# Interaction Zones
REST_ZONE_DWELL_TIME = 1.2      # seconds
SCROLL_ZONE_DWELL_TIME = 0.8
SCROLL_SPEED = 3                # lines per tick
ZONE_WIDTH = 120                # px
ZONE_HEIGHT = 300               # px
