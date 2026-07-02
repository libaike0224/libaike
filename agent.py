from vision.capture import ScreenCapture
from vision.detector import Detector
from control.mouse import Mouse
from ai.brain import Brain
from config import TEMPLATE_DIR


class VisionAgent:

    def __init__(self):

        self.capture = ScreenCapture()
        self.detector = Detector()
        self.mouse = Mouse()
        self.brain = Brain()

    def run(self, task):

        print("=" * 40)
        print(" VisionAgent v2.3 ")
        print("=" * 40)

        print(f"\n📌 任务：{task}")

        # =========================
        # ① 截图
        # =========================
        print("\n① 截图中...")

        pil_image, cv_image, image_path = self.capture.capture()

        print(f"截图保存：{image_path}")

        # =========================
        # ② Brain 决策（关键升级）
        # =========================
        print("\n② Brain 分析任务...")

        decision = self.brain.think(pil_image, task)

        print(f"决策结果：{decision}")

        # =========================
        # ③ 找目标
        # =========================
        print("\n③ 查找目标...")

        target = decision["target"]
        action = decision["action"]

        template_path = f"{TEMPLATE_DIR}/{target}.png"

        position = self.detector.find(
            cv_image,
            template_path
        )

        if position is None:

            print("❌ 未找到目标")

            return

        print(f"✔ 找到目标：{target} {position}")

        # =========================
        # ④ 执行动作
        # =========================
        print("\n④ 执行动作...")

        if action == "click":

            self.mouse.move_and_click(*position)

        elif action == "move":

            self.mouse.move(*position)

        else:

            print("未知动作")

        print("\n✅ 任务完成")