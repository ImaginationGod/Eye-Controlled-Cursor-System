import numpy as np

NOSE_TIP = 1
LEFT_IRIS = [468, 469, 470, 471]
RIGHT_IRIS = [472, 473, 474, 475]

class EyeTracker:
    def __init__(self):
        self.neutral_head = None
        self.neutral_eye = None

        # Max expected movement
        self.max_head = 0.05 # Adjust max_head (0.04–0.08)
        self.max_eye = 0.02 # Adjust max_eye (0.015–0.03)

    def _center(self, landmarks, indices):
        pts = np.array([[landmarks[i].x, landmarks[i].y] for i in indices])
        return pts.mean(axis=0)

    def get_control(self, landmarks):
        nose = np.array([landmarks[NOSE_TIP].x, landmarks[NOSE_TIP].y])
        eye = self._center(landmarks, LEFT_IRIS + RIGHT_IRIS)

        if self.neutral_head is None:
            self.neutral_head = nose
            self.neutral_eye = eye
            return 0.5, 0.5  # screen center

        # Relative movement
        head_dx = (nose[0] - self.neutral_head[0]) / self.max_head
        head_dy = (nose[1] - self.neutral_head[1]) / self.max_head

        eye_dx = (eye[0] - self.neutral_eye[0]) / self.max_eye
        eye_dy = (eye[1] - self.neutral_eye[1]) / self.max_eye

        # Combine (head = coarse, eye = fine)
        dx = 0.7 * head_dx + 0.3 * eye_dx
        dy = 0.7 * head_dy + 0.3 * eye_dy

        # Dead zone
        if abs(dx) < 0.05: dx = 0
        if abs(dy) < 0.05: dy = 0

        # Clamp
        dx = max(-1, min(1, dx))
        dy = max(-1, min(1, dy))

        # Convert to normalized screen position
        screen_x = 0.5 + dx * 0.5
        screen_y = 0.5 + dy * 0.5

        return screen_x, screen_y
