import cv2
import numpy as np


class ShakeDetector:

    def __init__(self, threshold=20):
        self.threshold = threshold
        self.previous_frame = None

    def detect(self, gray_frame):

        # First frame
        if self.previous_frame is None:
            self.previous_frame = gray_frame.copy()
            return False, 0.0

        # Compare current frame with previous frame
        difference = cv2.absdiff(
            gray_frame,
            self.previous_frame
        )

        movement = np.mean(difference)

        # Save current frame
        self.previous_frame = gray_frame.copy()

        # Detect strong sudden movement
        is_shaking = movement > self.threshold

        return is_shaking, movement