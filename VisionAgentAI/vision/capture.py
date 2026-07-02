import time
from pathlib import Path

import cv2
import mss
import numpy as np
from PIL import Image


class ScreenCapture:

    def __init__(self):

        self.save_dir = Path("images")
        self.save_dir.mkdir(exist_ok=True)

        self.sct = mss.mss()

        self.monitor = self.sct.monitors[1]

    def capture(self):

        screenshot = self.sct.grab(self.monitor)

        pil_image = Image.frombytes(
            "RGB",
            screenshot.size,
            screenshot.rgb
        )

        cv_image = np.array(screenshot)

        cv_image = cv2.cvtColor(
            cv_image,
            cv2.COLOR_BGRA2BGR
        )

        filename = self.save_dir / f"{int(time.time())}.png"

        pil_image.save(filename)

        return (
            pil_image,
            cv_image,
            filename
        )