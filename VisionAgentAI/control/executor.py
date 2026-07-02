import time


class Executor:
    """
    执行 Planner 生成的执行计划
    """

    def __init__(self, detector, mouse, logger):

        self.detector = detector
        self.mouse = mouse
        self.log = logger

    def execute(self, plan, cv_image, template_dir):

        self.log.step("④ Executor 开始执行")

        success = 0
        failed = 0

        for step in plan:

            try:

                action = step["action"]

                if action == "click":

                    if self._execute_click(
                        step,
                        cv_image,
                        template_dir
                    ):
                        success += 1
                    else:
                        failed += 1

                elif action == "wait":

                    self._execute_wait(step)
                    success += 1

                else:

                    self.log.warn(f"未知动作：{action}")
                    failed += 1

            except Exception as e:

                failed += 1
                self.log.error(f"Executor异常：{e}")

        self.log.info(
            f"执行完成：成功 {success}，失败 {failed}"
        )

    # ===================================
    # Click
    # ===================================

    def _execute_click(self, step, cv_image, template_dir):

        target = step["target"]

        self.log.info(f"执行点击：{target}")

        template = f"{template_dir}/{target}.png"

        position = self.detector.find(
            cv_image,
            template
        )

        if position is None:

            self.log.error(f"没有找到目标：{target}")
            return False

        self.mouse.move_and_click(*position)

        return True

    # ===================================
    # Wait
    # ===================================

    def _execute_wait(self, step):

        seconds = step.get("seconds", 1)

        self.log.info(f"等待 {seconds} 秒")

        time.sleep(seconds)