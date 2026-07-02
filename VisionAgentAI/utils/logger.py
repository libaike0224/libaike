import time


class Logger:
    """
    VisionAgent 日志系统
    """

    def __init__(self):

        self.start_time = time.time()

    def info(self, msg):

        print(f"[INFO] {msg}")

    def success(self, msg):

        print(f"[SUCCESS] {msg}")

    def warn(self, msg):

        print(f"[WARN] {msg}")

    def error(self, msg):

        print(f"[ERROR] {msg}")

    def step(self, msg):

        print(f"\n👉 {msg}")

    def time_cost(self):

        cost = time.time() - self.start_time

        print(f"\n⏱ 总耗时: {cost:.2f}s")