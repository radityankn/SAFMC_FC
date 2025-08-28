import cv2 as cv
import sys

myvideo = cv.VideoCapture(1)
if not myvideo.isOpened():
    print("no camera detected!")
    exit()
while True: 
    ret, frame = myvideo.read()
    if not ret:
        print("no frame received!")
        break
    cv.imshow("camera", frame)
    if cv.waitKey(1) == ord('q'):
        break

myvideo.release()
cv.destroyAllWindows()
