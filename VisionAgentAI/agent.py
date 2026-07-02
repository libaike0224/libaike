from vision.capture import ScreenCapture
from vision.detector import Detector

from control.mouse import Mouse
from control.executor import Executor

from ai.brain import Brain
from ai.planner import Planner

from config import TEMPLATE_DIR

from utils.logger import Logger


class VisionAgent:
    """
    VisionAgent 主控制器

    职责：
        1. 截图
        2. Brain 思考
        3. Planner 制定计划
        4. Executor 执行计划
    """

    def __init__(self):

        # ========= 基础模块 =========

        self.capture = ScreenCapture()
        self.detector = Detector()
        self.mouse = Mouse()
        self.log = Logger()

        # ========= AI =========

        self.brain = Brain()
        self.planner = Planner()

        # ========= 执行器 =========

        self.executor = Executor(
            self.detector,
            self.mouse,
            self.log
        )

    def run(self, task):

        self.log.step("VisionAgent v2.5 启动")
        self.log.info(f"任务: {task}")

        # =========================
        # ① 截图
        # =========================

        self.log.step("① 截图")

        pil_image, cv_image, image_path = self.capture.capture()

        self.log.success(f"截图完成: {image_path}")

        # =========================
        # ② Brain
        # =========================

        self.log.step("② Brain 分析")

        decision = self.brain.think(
            pil_image,
            task
        )

        self.log.info(f"决策: {decision}")

        # =========================
        # ③ Planner
        # =========================

        self.log.step("③ Planner")

        plan = self.planner.create_plan(
            decision
        )

        if not plan:

            self.log.error("Planner 没有生成计划")
            return

        # =========================
        # ④ Executor
        # =========================

        self.executor.execute(
            plan,
            cv_image,
            TEMPLATE_DIR
        )

        # =========================
        # 完成
        # =========================

        self.log.step("任务完成")

        self.log.time_cost()