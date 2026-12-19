import cv2
import numpy as np


class CameraCalibration:

    def __init__(self):
        self.brightness_values = []
        self.blur_values = []

    def add_frame(self, frame):

        # Convert frame to grayscale
        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # Calculate brightness
        brightness = np.mean(gray)

        # Calculate sharpness
        blur_value = cv2.Laplacian(
            gray,
            cv2.CV_64F
        ).var()

        # Store normal values
        self.brightness_values.append(brightness)
        self.blur_values.append(blur_value)

    def is_ready(self, required_frames=100):
        return len(self.brightness_values) >= required_frames

    def get_baseline(self):

        if not self.is_ready():
            return None

        return {
            "brightness": float(
                np.mean(self.brightness_values)
            ),

            "blur": float(
                np.mean(self.blur_values)
            )
        }

    def reset(self):
        self.brightness_values = []
        self.blur_values = []