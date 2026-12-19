import cv2

from backend.calibration import CameraCalibration

from backend.detectors.cover_detector import detect_cover
from backend.detectors.blur_detector import BlurDetector
from backend.detectors.darkness_detector import detect_darkness
from backend.detectors.freeze_detector import FreezeDetector
from backend.detectors.shake_detector import ShakeDetector
from backend.detectors.movement_detector import MovementDetector


class CameraManager:

    def __init__(self, camera_index=0):

        # Open camera
        self.camera = cv2.VideoCapture(camera_index)

        # Create detectors
        self.freeze_detector = FreezeDetector()
        self.shake_detector = ShakeDetector()
        self.movement_detector = MovementDetector()
        self.blur_detector = BlurDetector()

        # Movement reference status
        self.reference_set = False

        # Camera calibration system
        self.calibration = CameraCalibration()
        self.baseline = None


    def read_frame(self):

        success, frame = self.camera.read()

        if not success:
            return None

        return frame


    def calibrate(self, gray_frame):

        """
        Save the current camera view as the normal reference
        for movement detection.
        """

        self.movement_detector.set_reference(gray_frame)

        self.reference_set = True

        print("Movement reference saved.")


    def calibrate_camera(self, frame):

        """
        Collect normal frames and calculate
        the normal camera baseline.
        """

        self.calibration.add_frame(frame)

        if self.calibration.is_ready():

            self.baseline = self.calibration.get_baseline()

            return True

        return False


    def process_frame(self, frame):

        # Convert frame to grayscale
        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # -------------------------
        # CAMERA COVERED
        # -------------------------

        covered, brightness = detect_cover(gray)


        # -------------------------
        # BLUR - CALIBRATION BASED
        # -------------------------

        if self.baseline is not None:

            normal_blur = self.baseline["blur"]

            # Trigger when sharpness drops significantly
            blur_threshold = normal_blur * 0.50

        else:

            # Default threshold before calibration
            blur_threshold = 50

        # Persistent blur detection
        blurry, blur_value = self.blur_detector.detect(
            gray,
            blur_threshold
        )


        # -------------------------
        # DARKNESS - CALIBRATION BASED
        # -------------------------

        if self.baseline is not None:

            normal_brightness = self.baseline["brightness"]

            # Detect significant brightness drop
            darkness_threshold = normal_brightness * 0.60

            dark, darkness_value = detect_darkness(
                gray,
                threshold=darkness_threshold
            )

        else:

            dark, darkness_value = detect_darkness(gray)


        # -------------------------
        # FREEZE DETECTION
        # -------------------------

        frozen, frame_change = self.freeze_detector.detect(
            gray
        )


        # -------------------------
        # SHAKE DETECTION
        # -------------------------

        shaking, movement_value = self.shake_detector.detect(
            gray
        )


        # -------------------------
        # CAMERA MOVEMENT
        # -------------------------

        camera_moved = False
        movement_score = 0.0

        if self.reference_set:

            camera_moved, movement_score = (
                self.movement_detector.detect(gray)
            )


        # -------------------------
        # RETURN RESULTS
        # -------------------------

        return {
            "covered": covered,
            "brightness": brightness,

            "blurry": blurry,
            "blur_value": blur_value,

            "dark": dark,
            "darkness_value": darkness_value,

            "frozen": frozen,
            "frame_change": frame_change,

            "shaking": shaking,
            "movement_value": movement_value,

            "camera_moved": camera_moved,
            "movement_score": movement_score
        }


    def release(self):

        self.camera.release()