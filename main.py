import time
import cv2
import pyautogui

from core.camera import Camera
from core.face_mesh import FaceMesh
from core.eye_tracker import EyeTracker
from core.blink_detector import BlinkDetector
from core.cursor_controller import CursorController
from core.interaction_zones import InteractionZones

from utils.fps_counter import FPSCounter
from ui.overlay import draw_face_ui, draw_status
from ui.zones_overlay import draw_zones
from ui.debug_overlay import draw_debug_info

screen_w, screen_h = pyautogui.size()
zones = InteractionZones()

camera = Camera()
face_mesh = FaceMesh("models/face_landmarker.task")
eye_tracker = EyeTracker()
blink_detector = BlinkDetector()
cursor = CursorController()
fps_counter = FPSCounter()

timestamp = 0

while True:
    frame = camera.get_frame()
    if frame is None:
        break

    landmarks = face_mesh.process(frame, timestamp)
    timestamp += 1

    blink = False
    if landmarks:
        pos = eye_tracker.get_control(landmarks)
        zones.update(pos)
    
        sx, sy = pos
        x = int(sx * screen_w)
        y = int(sy * screen_h)
        debug = zones.debug_state(x, y)
        debug_lines = [
            f"Cursor PX: {debug['cursor_px']}",
            f"In Rest Zone: {debug['in_rest']}",
            f"In Scroll Zone: {debug['in_scroll']}",
            f"Click: {debug['click_enabled']}",
            f"Direction: {debug['direction']}",
        ]
        draw_debug_info(frame, debug_lines)

        blink = blink_detector.detect(landmarks)
        cursor.update(pos, blink, click_enabled=zones.click_enabled)
        draw_face_ui(frame, landmarks)

    fps = fps_counter.update()

    # Draw overlays every frame
    draw_zones(frame, screen_w, screen_h, zones.click_enabled)
    draw_status(frame, fps, blink, zones.click_enabled)

    cv2.imshow("Eye Controlled Cursor", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

camera.release()
cv2.destroyAllWindows()
