import cv2

def show_calibration(frame):
    h, w, _ = frame.shape
    cv2.circle(frame, (w//2, h//2), 10, (255,0,0), -1)
    cv2.putText(frame, "Look at the dot",
                (w//2 - 100, h//2 - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)
