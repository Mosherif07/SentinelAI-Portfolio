import cv2
import os
import time
from datetime import datetime

from backend.camera_manager import CameraManager
from backend.tampering_engine import TamperingEngine
from backend.database.database_manager import DatabaseManager


# --------------------------------
# CREATE EVIDENCE FOLDER
# --------------------------------

os.makedirs("evidence", exist_ok=True)


# --------------------------------
# CREATE CAMERA AND ENGINE
# --------------------------------

camera = CameraManager(0)
engine = TamperingEngine()
db = DatabaseManager()

print("SentinelAI starting...")
print("Press C to start camera calibration.")
print("Press Q to quit.")


# --------------------------------
# CALIBRATION STATES
# --------------------------------

calibration_started = False
calibrated = False


# --------------------------------
# GLOBAL EVIDENCE COOLDOWN
# --------------------------------

last_saved_time = 0
cooldown_seconds = 5


while True:

    # Read camera frame
    frame = camera.read_frame()

    if frame is None:
        print("ERROR: Could not access camera.")
        break


    # --------------------------------
    # BEFORE CALIBRATION
    # --------------------------------

    if not calibration_started:

        cv2.putText(
            frame,
            "Press C to start calibration",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )


    # --------------------------------
    # CALIBRATION IN PROGRESS
    # --------------------------------

    elif calibration_started and not calibrated:

        calibration_complete = camera.calibrate_camera(frame)

        progress = len(
            camera.calibration.brightness_values
        )

        cv2.putText(
            frame,
            f"CALIBRATING: {progress}/100",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        if calibration_complete:

            calibrated = True

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            # Save movement reference
            camera.calibrate(gray)

            print("Camera calibration completed!")
            print("Baseline:", camera.baseline)


    # --------------------------------
    # NORMAL MONITORING
    # --------------------------------

    else:

        # Process all detectors
        results = camera.process_frame(frame)


        # --------------------------------
        # DISPLAY VALUES
        # --------------------------------

        cv2.putText(
            frame,
            f"Brightness: {results['brightness']:.2f}",
            (20, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Blur: {results['blur_value']:.2f}",
            (20, 55),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Movement: {results['movement_value']:.2f}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )


        # --------------------------------
        # GET FINAL DECISION
        # --------------------------------

        status = engine.analyze(results)


        # --------------------------------
        # SAVE EVIDENCE WITH
        # GLOBAL 5-SECOND COOLDOWN
        # --------------------------------

        current_time = time.time()

        if (
            status != "CAMERA NORMAL"
            and current_time - last_saved_time
            >= cooldown_seconds
        ):

            timestamp = datetime.now().strftime(
                "%Y-%m-%d_%H-%M-%S"
            )

            filename = (
                f"evidence/{status}_{timestamp}.jpg"
            )

            cv2.imwrite(
                filename,
                frame
            )

            print(
                f"Evidence saved: {filename}"
            )
            db.save_alert(
                status,
                filename
            )


            # Update global cooldown time
            last_saved_time = current_time


        # --------------------------------
        # CHOOSE STATUS COLOR
        # --------------------------------

        if status == "CAMERA NORMAL":

            status_color = (0, 255, 0)

        elif (
            status == "CAMERA BLURRY"
            or status == "ABNORMAL DARKNESS"
        ):

            status_color = (0, 165, 255)

        else:

            status_color = (0, 0, 255)


        # --------------------------------
        # DISPLAY STATUS
        # --------------------------------

        cv2.putText(
            frame,
            status,
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            status_color,
            2
        )


    # --------------------------------
    # SHOW CAMERA
    # --------------------------------

    cv2.imshow(
        "SentinelAI",
        frame
    )


    # --------------------------------
    # KEYBOARD CONTROLS
    # --------------------------------

    key = cv2.waitKey(1) & 0xFF


    # Start calibration
    if (
        key == ord("c")
        and not calibration_started
    ):

        calibration_started = True

        print("Calibration started.")
        print("Keep the camera in its normal position.")


    # Quit
    elif key == ord("q"):

        break


# --------------------------------
# RELEASE CAMERA
# --------------------------------

camera.release()
cv2.destroyAllWindows()

db.close()

print("SentinelAI stopped.")