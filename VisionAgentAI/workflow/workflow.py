class Workflow:
    """
    将 Planner 输出升级为结构化任务流
    """

    def __init__(self, logger):
        self.log = logger

    def build(self, plan):

        self.log.step("⑤ Workflow 构建任务流")

        workflow = {
            "type": "task",
            "steps": []
        }

        for i, step in enumerate(plan):

            node = {
                "id": i + 1,
                "action": step.get("action"),
                "data": step
            }

            workflow["steps"].append(node)

        self.log.info(f"任务节点数量: {len(workflow['steps'])}")

        return workflow