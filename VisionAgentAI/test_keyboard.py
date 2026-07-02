import time

from control.keyboard import Keyboard

keyboard = Keyboard()

print("3 秒后开始输入...")

time.sleep(3)

keyboard.type_text("Hello VisionAgent!")

keyboard.press("enter")