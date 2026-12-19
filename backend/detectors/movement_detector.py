import cv2
import numpy as np


class MovementDetector:

    def __init__(
        self,
        min_matches=20,
        persistence_frames=8
    ):

        self.min_matches = min_matches
        self.persistence_frames = persistence_frames

        # ORB feature detector
        self.orb = cv2.ORB_create(
            nfeatures=1500
        )

        # Feature matcher
        self.matcher = cv2.BFMatcher(
            cv2.NORM_HAMMING,
            crossCheck=True
        )

        # Normal camera reference
        self.reference_gray = None

        # Movement persistence counter
        self.movement_counter = 0


    def set_reference(self, gray_frame):

        # Save the normal camera view
        self.reference_gray = gray_frame.copy()

        # Reset counter
        self.movement_counter = 0


    def detect(self, gray_frame):

        # Check reference
        if self.reference_gray is None:
            return False, 0.0

        # Find ORB features in reference frame
        kp1, des1 = self.orb.detectAndCompute(
            self.reference_gray,
            None
        )

        # Find ORB features in current frame
        kp2, des2 = self.orb.detectAndCompute(
            gray_frame,
            None
        )

        # Not enough features
        if des1 is None or des2 is None:

            self.movement_counter = 0

            return False, 0.0

        # Match features
        matches = self.matcher.match(
            des1,
            des2
        )

        # If too few matches, do not assume movement
        if len(matches) < self.min_matches:

            self.movement_counter = 0

            return False, 0.0

        # Sort matches by quality
        matches = sorted(
            matches,
            key=lambda x: x.distance
        )

        # Use best matches
        good_matches = matches[:50]

        # Need enough points for geometry calculation
        if len(good_matches) < 4:

            return False, 0.0

        # Get matching point locations
        src_points = np.float32([
            kp1[m.queryIdx].pt
            for m in good_matches
        ]).reshape(-1, 1, 2)

        dst_points = np.float32([
            kp2[m.trainIdx].pt
            for m in good_matches
        ]).reshape(-1, 1, 2)

        # Estimate geometric transformation using RANSAC
        matrix, mask = cv2.estimateAffinePartial2D(
            src_points,
            dst_points,
            method=cv2.RANSAC
        )

        # Transformation failed
        if matrix is None:

            self.movement_counter = 0

            return False, 0.0

        # Extract translation values
        tx = matrix[0, 2]
        ty = matrix[1, 2]

        # Calculate camera movement amount
        movement_score = float(
            np.sqrt(tx ** 2 + ty ** 2)
        )

        # A real camera movement changes the whole scene
        possible_movement = movement_score > 10

        # Require movement to persist
        if possible_movement:

            self.movement_counter += 1

        else:

            self.movement_counter = 0

        # Final movement decision
        is_moved = (
            self.movement_counter >=
            self.persistence_frames
        )

        return is_moved, movement_score