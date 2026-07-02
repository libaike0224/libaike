import time

import pyautogui


class Mouse:
    """
    鼠标控制器
    """

    def __init__(self):

        # 鼠标快速移动到左上角可立即停止程序
        pyautogui.FAILSAFE = True

    def move(self, x, y, duration=0.5):
        """
        移动鼠标
        """

        print(f"移动鼠标到：({x}, {y})")

        pyautogui.moveTo(
            x,
            y,
            duration=duration
        )

    def click(self):
        """
        左键点击
        """

        print("执行左键点击")

        pyautogui.click()

    def double_click(self):
        """
        双击
        """

        print("执行双击")

        pyautogui.doubleClick()

    def right_click(self):
        """
        右键点击
        """

        print("执行右键点击")

        pyautogui.rightClick()

    def move_and_click(self, x, y):
        """
        移动到目标并点击
        """

        self.move(x, y)

        # 模拟人的反应速度
        time.sleep(0.3)

        self.click()

    def move_and_double_click(self, x, y):
        """
        移动到目标并双击
        """

        self.move(x, y)

        time.sleep(0.3)

        self.double_click()

    def drag(self, x, y, duration=1):
        """
        拖拽鼠标
        """

        pyautogui.dragTo(
            x,
            y,
            duration=duration,
            button="left"
        )

    def scroll(self, amount):
        """
        滚轮
        """

        pyautogui.scroll(amount)

    def position(self):
        """
        当前鼠标位置
        """

        return pyautogui.position()

    def size(self):
        """
        屏幕大小
        """

        return pyautogui.size()