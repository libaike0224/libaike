class Planner:
    """
    VisionAgent Planner

    把 Brain 的决策转换成执行计划
    """

    def create_plan(self, decision):

        print("=" * 40)
        print(" VisionAgent Planner ")
        print("=" * 40)

        plan = []

        action = decision["action"]
        target = decision["target"]

        if action == "click":

            plan.append({
                "action": "click",
                "target": target
            })

        print("生成执行计划：")

        for step in plan:

            print(step)

        return plan