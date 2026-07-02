import time


class Executor:
    """
    VisionAgent v2.7 Executor (Action Engine)

    作用：
    - 执行 Planner 输出的 action list
    - 解耦 if/elif
    - 支持扩展 action
    """

    def __init__(self, detector, mouse, keyboard, logger):
        self.detector = detector
        self.mouse = mouse
        self.keyboard = keyboard
        self.log = logger

        # Action 注册中心（核心升级点）
        self.handlers = {
            "click": self._execute_click,
            "wait": self._execute_wait,
            "type": self._execute_type,
            "press": self._execute_press,
            "hotkey": self._execute_hotkey,
        }

    # =========================
    # 主入口
    # =========================
    def execute(self, plan, cv_image, template_dir):
        self.log.step("④ Executor 开始执行")

        for step in plan:
            try:
                action = step.get("action")

                handler = self.handlers.get(action)

                if not handler:
                    self.log.warn(f"未知动作: {action}")
                    continue

                handler(step, cv_image, template_dir)

            except Exception as e:
                self.log.error(f"执行失败: {e}")

        self.log.step("执行完成")

    # =========================
    # click
    # =========================
    def _execute_click(self, step, cv_image, template_dir):
        target = step.get("target")

        template_path = f"{template_dir}/{target}.png"

        position = self.detector.find(cv_image, template_path)

        if position is None:
            self.log.error(f"未找到目标: {target}")
            return

        self.log.info(f"点击目标: {target} -> {position}")

        self.mouse.move_and_click(*position)

    # =========================
    # wait
    # =========================
    def _execute_wait(self, step, *_):
        seconds = step.get("seconds", 1)

        self.log.info(f"等待 {seconds} 秒")

        time.sleep(seconds)

    # =========================
    # type（键盘输入）
    # =========================
    def _execute_type(self, step, *_):
        text = step.get("text", "")

        self.log.info(f"输入文本: {text}")

        self.keyboard.type(text)

    # =========================
    # press（单键）
    # =========================
    def _execute_press(self, step, *_):
        key = step.get("key")

        self.log.info(f"按键: {key}")

        self.keyboard.press(key)

    # =========================
    # hotkey（组合键）
    # =========================
    def _execute_hotkey(self, step, *_):
        keys = step.get("keys", [])

        self.log.info(f"组合键: {keys}")

        self.keyboard.hotkey(*keys)