import cv2
import numpy as np
import time


class FreezeDetector:

    def __init__(self, freeze_time=3.0, threshold=0.5):
        self.freeze_time = freeze_time
        self.threshold = threshold

        self.previous_frame = None
        self.freeze_start = None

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

        change = np.mean(difference)

        # Save current frame
        self.previous_frame = gray_frame.copy()

        # Check if image has almost no change
        if change < self.threshold:

            if self.freeze_start is None:
                self.freeze_start = time.time()

            duration = time.time() - self.freeze_start

            # Frozen for required time
            if duration >= self.freeze_time:
                return True, change

        else:
            # Image changed, so reset freeze timer
            self.freeze_start = None

        return False, change