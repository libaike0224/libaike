from vision.capture import ScreenCapture
from control.mouse import Mouse


def main():

    print("=" * 40)
    print(" VisionAgent v1.0")
    print("=" * 40)

    vision = ScreenCapture()

    mouse = Mouse()

    print("\n① 开始截图...")

    image_path = vision.capture()

    print(f"截图保存：{image_path}")

    print("\n② 鼠标移动到屏幕中央...")

    mouse.move_to_center()

    print("\nVisionAgent 运行完成。")


if __name__ == "__main__":
    main()