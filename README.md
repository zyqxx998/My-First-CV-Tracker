# Simple HSV Color Tracker
这是我的第一个 Python 视觉项目，实现了基于 HSV 空间的实时颜色追踪。
其中，tracker.py是我用于学习python的代码，通过滑块调节颜色；self.py 是我学习后自己写出来的，只识别浅蓝色。

## 功能特点
* 使用 OpenCV 调用摄像头。
* 自动寻找指定颜色范围内的最大物体。
* 实时计算并显示中心坐标 $(cX, cY)$。

## 如何运行
1. 安装依赖：`pip install opencv-python numpy`
2. 运行脚本：`python self.py`
3. 按 `Esc` 键退出。
