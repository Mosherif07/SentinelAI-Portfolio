import numpy as np


def detect_darkness(gray_frame, threshold=25):
    """
    Detect abnormal darkness using average brightness.
    """

    brightness = np.mean(gray_frame)

    is_dark = brightness < threshold

    return is_dark, brightness