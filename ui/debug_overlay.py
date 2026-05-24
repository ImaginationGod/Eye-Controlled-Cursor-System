import cv2

def draw_debug_info(frame, data, x=10, y=20):
    for i, line in enumerate(data):
        cv2.putText(
            frame,
            line,
            (x, y + i * 18),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 255),
            1,
            cv2.LINE_AA
        )
