class Calibration:
    def __init__(self):
        self.samples = []

    def add(self, gaze):
        self.samples.append(gaze)

    def compute(self):
        if self.samples:
            return sum(self.samples) / len(self.samples)
        return None
