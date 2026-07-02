import pyautogui


class Keyboard:
    """
    键盘控制类
    """

    def __init__(self):

        pyautogui.FAILSAFE = True

    def type_text(self, text, interval=0.03):
        """
        输入文字
        """

        print(f"输入文字：{text}")

        pyautogui.write(
            text,
            interval=interval
        )

    def press(self, key):
        """
        按下单个按键
        """

        print(f"按键：{key}")

        pyautogui.press(key)

    def hotkey(self, *keys):
        """
        快捷键
        """

        print(f"快捷键：{' + '.join(keys)}")

        pyautogui.hotkey(*keys)