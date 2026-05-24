import cv2

NOSE_TIP = 1

def draw_face_ui(frame, landmarks):
    h, w, _ = frame.shape

    # Nose reference
    nx = int(landmarks[NOSE_TIP].x * w)
    ny = int(landmarks[NOSE_TIP].y * h)
    cv2.circle(frame, (nx, ny), 6, (0, 0, 255), -1)

    # Dead zone box
    cv2.rectangle(
        frame,
        (w//2 - 40, h//2 - 40),
        (w//2 + 40, h//2 + 40),
        (255, 255, 0),
        2
    )

def draw_status(frame, fps, blink, click):
    cv2.putText(frame, f"FPS: {fps}", (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

    if blink and click:
        cv2.putText(frame, "CLICK", (20, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)
        
    if blink and not click:
        cv2.putText(frame, "BLINK (CLICK DISABLED)", (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,165,255), 2)

    if not click:
        cv2.putText(frame, "CLICK LOCKED", (20, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)
