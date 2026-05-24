import numpy as np

def distance(p1, p2):
    return np.linalg.norm(
        np.array([p1.x, p1.y]) - np.array([p2.x, p2.y])
    )

def normalize(vec):
    return vec / (np.linalg.norm(vec) + 1e-6)
