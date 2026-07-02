from pathlib import Path

import cv2
import numpy as np


class Detector:
    """
    图像检测器
    """

    def __init__(self):

        # 最低匹配度
        self.threshold = 0.75

    def find(self, screen, template_path):
        """
        在 screen 中寻找 template

        参数：
            screen(OpenCV图片)
            template_path(模板路径)

        返回：
            (x, y) 或 None
        """

        template_path = Path(template_path)

        if not template_path.exists():

            print(f"模板不存在：{template_path}")

            return None

        template = cv2.imread(str(template_path))

        if template is None:

            print("模板读取失败")

            return None

        screen_gray = cv2.cvtColor(
            screen,
            cv2.COLOR_BGR2GRAY
        )

        template_gray = cv2.cvtColor(
            template,
            cv2.COLOR_BGR2GRAY
        )

        result = cv2.matchTemplate(
            screen_gray,
            template_gray,
            cv2.TM_CCOEFF_NORMED
        )

        _, max_val, _, max_loc = cv2.minMaxLoc(result)

        print(f"匹配度：{max_val:.3f}")

        if max_val < self.threshold:

            return None

        h, w = template_gray.shape

        center_x = max_loc[0] + w // 2
        center_y = max_loc[1] + h // 2

        print(f"目标坐标：({center_x}, {center_y})")

        return center_x, center_y

    def draw_result(
        self,
        screen,
        position,
        template_path,
        output="images/result.png"
    ):
        """
        在检测结果上画框
        """

        if position is None:
            return

        template = cv2.imread(str(template_path))

        h, w = template.shape[:2]

        x = position[0] - w // 2
        y = position[1] - h // 2

        cv2.rectangle(
            screen,
            (x, y),
            (x + w, y + h),
            (0, 0, 255),
            2
        )

        cv2.imwrite(output, screen)

        print(f"结果图片保存：{output}")