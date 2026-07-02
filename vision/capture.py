import time
from pathlib import Path

import mss
from PIL import Image


class ScreenCapture:

    def __init__(self):

        self.save_dir = Path("images")
        self.save_dir.mkdir(exist_ok=True)

    def capture(self):

        with mss.mss() as sct:

            monitor = sct.monitors[1]

            screenshot = sct.grab(monitor)

            image = Image.frombytes(
                "RGB",
                screenshot.size,
                screenshot.rgb
            )

            filename = self.save_dir / f"{int(time.time())}.png"

            image.save(filename)

            return filename