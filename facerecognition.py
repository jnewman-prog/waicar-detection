print ("Hello, World!")
import cv2, random

cam = cv2.VideoCapture(0)

cascade = cv2.CascadeClassifier("cars.xml")
while True:
    ret, frame = cam.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cars = cascade.detectMultiScale(gray, 1.1, 1)
    for (x,y,w,h) in cars:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),2)
    cv2.imshow("Car Detection", frame)
    if cv2.waitKey(33) == 27:
        break 
    