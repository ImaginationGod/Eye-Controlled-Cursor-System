import numpy as np
from utils.math_utils import distance
from config.settings import BLINK_THRESHOLD

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

class BlinkDetector:
    def eye_aspect_ratio(self, eye):
        v1 = distance(eye[1], eye[5])
        v2 = distance(eye[2], eye[4])
        h = distance(eye[0], eye[3])
        return (v1 + v2) / (2.0 * h)

    def detect(self, landmarks):
        left = [landmarks[i] for i in LEFT_EYE]
        right = [landmarks[i] for i in RIGHT_EYE]

        left_ear = self.eye_aspect_ratio(left)
        right_ear = self.eye_aspect_ratio(right)

        return (left_ear + right_ear) / 2 < BLINK_THRESHOLD
