from vision.capture import ScreenCapture
from vision.detector import Detector
from control.mouse import Mouse
from ai.brain import Brain
from ai.planner import Planner
from config import TEMPLATE_DIR
from utils.logger import Logger


class VisionAgent:

    def __init__(self):

        self.capture = ScreenCapture()
        self.detector = Detector()
        self.mouse = Mouse()
        self.brain = Brain()
        self.planner = Planner()
        self.log = Logger()

    def run(self, task):

        self.log.step("VisionAgent v2.4 启动")
        self.log.info(f"任务: {task}")

        # =========================
        # 1. 截图
        # =========================
        self.log.step("① 截图")

        pil_image, cv_image, image_path = self.capture.capture()

        self.log.success(f"截图完成: {image_path}")

        # =========================
        # 2. Brain 决策
        # =========================
        self.log.step("② Brain 分析")

        decision = self.brain.think(pil_image, task)

        self.log.info(f"决策: {decision}")

        # =========================
        # 3. Planner 生成计划（🔥新增）
        # =========================
        self.log.step("③ Planner 生成执行计划")

        plan = self.planner.create_plan(decision)

        if not plan:

            self.log.error("没有生成执行计划")
            return

        # =========================
        # 4. 执行计划（核心升级）
        # =========================
        self.log.step("④ 执行计划")

        for step in plan:

            action = step["action"]

            try:

                # =========================
                # click
                # =========================
                if action == "click":

                    target = step["target"]

                    template_path = f"{TEMPLATE_DIR}/{target}.png"

                    position = self.detector.find(
                        cv_image,
                        template_path
                    )

                    if position is None:

                        self.log.error(f"未找到目标: {target}")
                        continue

                    self.mouse.move_and_click(*position)

                # =========================
                # wait
                # =========================
                elif action == "wait":

                    import time
                    time.sleep(step.get("seconds", 1))

                else:

                    self.log.warn(f"未知动作: {action}")

            except Exception as e:

                self.log.error(f"执行失败: {e}")

        # =========================
        # 5. 完成
        # =========================
        self.log.step("任务完成")

        self.log.time_cost()