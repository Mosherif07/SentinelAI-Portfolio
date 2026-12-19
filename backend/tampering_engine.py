class TamperingEngine:

    def analyze(self, results):

        # Default status
        status = "CAMERA NORMAL"

        # Highest priority: Camera Covered
        if results["covered"] and results["blur_value"] < 20:
            status = "CAMERA COVERED"

        # Freeze
        elif results["frozen"]:
            status = "VIDEO FROZEN"

        # Shake
        elif results["shaking"] and results["movement_value"] > 20:
            status = "CAMERA SHAKE"

        # Camera moved
        elif results["camera_moved"]:
            status = "CAMERA MOVED"

        # Blur
        elif results["blurry"] and not results["shaking"]:
            status = "CAMERA BLURRY"

        # Darkness
        elif results["dark"] and not results["covered"]:
            status = "ABNORMAL DARKNESS"

        return status