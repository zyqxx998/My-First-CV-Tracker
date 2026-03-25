import cv2
import numpy as np

cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()
    if not ret:
        break
    #放处理逻辑
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    lower=np.array([90,30,102])
    higher=np.array([107,255,255])
    
    mask=cv2.inRange(hsv,lower,higher)
    cv2.imshow("Mask",mask)

    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if len(contours)>0:
        c=max(contours,key=cv2.contourArea)
        x,y,w,h=cv2.boundingRect(c)
        cX=x+w//2
        cY=y+h//2
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),3)
        cv2.circle(frame,(cX,cY),3,(0,0,255),-1)
        cv2.putText(frame,f"mask:{cX},{cY}",(20,40),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),1)


    cv2.imshow("video",frame)

    key=cv2.waitKey(1)
    if key == 27:break

    
cap.release()
cv2.destroyAllWindows

