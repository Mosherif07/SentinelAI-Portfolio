import cv2
import numpy as np


def detect_cover(gray_frame, brightness_threshold=15, edge_threshold=5):
    """
    Detect possible camera covering.

    A covered camera usually has:
    - Very low brightness
    - Very low visible edges / texture
    """

    # Calculate average brightness
    brightness = np.mean(gray_frame)

    # Detect edges
    edges = cv2.Canny(gray_frame, 50, 150)

    # Calculate percentage of edge pixels
    edge_percentage = (
        np.count_nonzero(edges) / edges.size
    ) * 100

    # Camera is likely covered only when
    # both brightness and scene texture are very low
    is_covered = (
        brightness < brightness_threshold
        and edge_percentage < edge_threshold
    )

    return is_covered, brightness