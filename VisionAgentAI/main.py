from agent import VisionAgent


def main():

    agent = VisionAgent()

    # 🧠 这里开始变成“任务输入”
    task = "打开Edge"

    agent.run(task)


if __name__ == "__main__":
    main()