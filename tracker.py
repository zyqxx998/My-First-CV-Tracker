import cv2
import numpy as np

def nothing(x):
    pass

# 创建一个用于放置滑动条的窗口
cv2.namedWindow("Tracking Controls")
cv2.resizeWindow("Tracking Controls", 640, 300)

# 创建 HSV 调节滑块 (H: 色调, S: 饱和度, V: 亮度)
cv2.createTrackbar("LH", "Tracking Controls", 0, 179, nothing)
cv2.createTrackbar("LS", "Tracking Controls", 0, 255, nothing)
cv2.createTrackbar("LV", "Tracking Controls", 0, 255, nothing)
cv2.createTrackbar("UH", "Tracking Controls", 179, 179, nothing)
cv2.createTrackbar("US", "Tracking Controls", 255, 255, nothing)
cv2.createTrackbar("UV", "Tracking Controls", 255, 255, nothing)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()#解包操作，cap.read本身返回两个值（元组）；给ret返回bool型，后者返回一个图像。
    if not ret:
        break

    # 转换色彩空间
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)#BGR顺序：blue green red

    # 从滑块获取当前的 HSV 阈值
    l_h = cv2.getTrackbarPos("LH", "Tracking Controls")
    l_s = cv2.getTrackbarPos("LS", "Tracking Controls")
    l_v = cv2.getTrackbarPos("LV", "Tracking Controls")
    u_h = cv2.getTrackbarPos("UH", "Tracking Controls")
    u_s = cv2.getTrackbarPos("US", "Tracking Controls")
    u_v = cv2.getTrackbarPos("UV", "Tracking Controls")

    lower_color = np.array([l_h, l_s, l_v])
    upper_color = np.array([u_h, u_s, u_v])

    # 根据阈值提取目标颜色
    mask = cv2.inRange(hsv, lower_color, upper_color)
    
    # 简单的形态学处理（让白色区域更整洁）
    mask = cv2.erode(mask, None, iterations=1)
    mask = cv2.dilate(mask, None, iterations=2)

    # 寻找轮廓并画图
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if contours:
        c = max(contours, key=cv2.contourArea)
        if cv2.contourArea(c) > 500: # 过滤太小的噪点
            x, y, w, h = cv2.boundingRect(c)
            cX=x+w//2
            cY=y+h//2
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
            cv2.circle(frame,(cX,cY),3,(0,0,255),-1)
            cv2.putText(frame,f"Target:{cX},{cY}",(20,40),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,0,255),2)
    # 显示结果
    cv2.imshow("Original", frame)
    cv2.imshow("Mask (Target)", mask) # 你看这个窗口来调滑块

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()