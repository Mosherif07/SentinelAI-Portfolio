import cv2


class BlurDetector:

    def __init__(self, persistence_frames=10):
        """
        Blur must continue for multiple frames
        before CAMERA BLURRY is triggered.
        """

        self.persistence_frames = persistence_frames
        self.blur_counter = 0


    def detect(self, gray_frame, threshold):

        # Calculate image sharpness
        blur_value = cv2.Laplacian(
            gray_frame,
            cv2.CV_64F
        ).var()

        # Check whether the image is blurry
        if blur_value < threshold:

            self.blur_counter += 1

        else:

            # Reset when image becomes normal again
            self.blur_counter = 0

        # Trigger only if blur continues
        # for several frames
        is_blurry = (
            self.blur_counter >=
            self.persistence_frames
        )

        return is_blurry, blur_value