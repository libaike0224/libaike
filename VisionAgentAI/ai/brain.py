class Brain:
    """
    VisionAgent AI 大脑
    """

    def think(self, image, task):
        """
        根据任务决定执行什么动作
        """

        print("=" * 40)
        print(" VisionAgent Brain ")
        print("=" * 40)

        print(f"收到任务：{task}")
        print(f"图片大小：{image.size}")

        task_lower = task.lower()

        # =========================
        # 根据任务决定目标
        # =========================

        if "edge" in task_lower:
            target = "edge"

        elif "chrome" in task_lower:
            target = "chrome"

        elif "vscode" in task_lower or "vs code" in task_lower:
            target = "vscode"

        elif "微信" in task:
            target = "wechat"

        else:
            target = "edge"

        decision = {
            "action": "click",
            "target": target
        }

        print("Brain 决策：")
        print(decision)

        return decision