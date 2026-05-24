import cv2
from config.settings import ZONE_WIDTH, ZONE_HEIGHT

def draw_zones(frame, screen_w, screen_h, locked):
    h, w, _ = frame.shape

    scale_x = w / screen_w
    scale_y = h / screen_h

    # Rest zone (right)
    rx = int((screen_w - ZONE_WIDTH) * scale_x)
    ry = int(((screen_h - ZONE_HEIGHT) // 2) * scale_y)
    rw = int(ZONE_WIDTH * scale_x)
    rh = int(ZONE_HEIGHT * scale_y)

    color = (0, 0, 255) if locked else (0, 255, 255)
    cv2.rectangle(frame, (rx, ry), (rx + rw, ry + rh), color, 2)
    cv2.putText(frame, "REST", (rx + 5, ry - 5),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

    # Scroll zone (left)
    sx = 0
    sy = ry
    sw = rw
    sh = rh

    cv2.rectangle(frame, (sx, sy), (sx + sw, sy + sh), (255, 255, 0), 2)
    cv2.line(frame, (sx, sy + sh // 2), (sx + sw, sy + sh // 2), (255, 255, 0), 1)

    cv2.putText(frame, "UP", (sx + 5, sy + 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
    cv2.putText(frame, "DOWN", (sx + 5, sy + sh - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
