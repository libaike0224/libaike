import pyautogui


class Mouse:

    def __init__(self):

        pyautogui.FAILSAFE = True

    def move_to_center(self):

        width, height = pyautogui.size()

        center_x = width // 2
        center_y = height // 2

        print(f"屏幕分辨率：{width} × {height}")
        print(f"移动到：({center_x}, {center_y})")

        pyautogui.moveTo(
            center_x,
            center_y,
            duration=1
        )

        print("鼠标移动完成。")