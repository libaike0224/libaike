from vision.capture import ScreenCapture
from vision.detector import Detector
from control.mouse import Mouse
from ai.brain import Brain
from config import TEMPLATE_DIR
from utils.logger import Logger


class VisionAgent:

    def __init__(self):

        self.capture = ScreenCapture()
        self.detector = Detector()
        self.mouse = Mouse()
        self.brain = Brain()
        self.log = Logger()

    def run(self, task):

        self.log.step("VisionAgent v2.3.1 启动")
        self.log.info(f"任务: {task}")

        # =========================
        # 1. 截图
        # =========================
        self.log.step("① 截图")

        pil_image, cv_image, image_path = self.capture.capture()

        self.log.success(f"截图完成: {image_path}")

        # =========================
        # 2. Brain决策
        # =========================
        self.log.step("② Brain 分析")

        decision = self.brain.think(pil_image, task)

        self.log.info(f"决策: {decision}")

        # =========================
        # 3. 找目标（带重试）
        # =========================
        self.log.step("③ 查找目标")

        target = decision["target"]
        action = decision["action"]

        template_path = f"{TEMPLATE_DIR}/{target}.png"

        position = None

        # 🔥 Retry机制（关键优化）
        for i in range(3):

            self.log.info(f"尝试第 {i+1} 次识别...")

            position = self.detector.find(
                cv_image,
                template_path
            )

            if position is not None:
                break

        if position is None:

            self.log.error("未找到目标，任务终止")
            return

        self.log.success(f"找到目标: {target} {position}")

        # =========================
        # 4. 执行动作
        # =========================
        self.log.step("④ 执行动作")

        try:

            if action == "click":

                self.mouse.move_and_click(*position)

            elif action == "move":

                self.mouse.move(*position)

            else:

                self.log.warn("未知动作")

        except Exception as e:

            self.log.error(f"执行失败: {e}")
            return

        # =========================
        # 5. 完成
        # =========================
        self.log.step("任务完成")

        self.log.time_cost()