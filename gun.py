import numpy as np
import cv2
import imutils
import datetime
import winsound

gun_cascading = cv2.CascadeClassifier(
'C:\\Users\\Pratham Verma\\OneDrive\\Desktop\\PROJECTS\\weapondetect\\gun_cascade.xml')

camera = cv2.VideoCapture(0)

gun_exist = False

while True:

    ret, frame = camera.read()

    frame = imutils.resize(frame, width=500)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    gun = gun_cascading.detectMultiScale(gray, 1.5, 8, minSize=(150,150))

    if len(gun) > 0:
        gun_exist = True

        winsound.Beep(1000, 500)

        cv2.imwrite("gun_detected.jpg", frame)

        cv2.putText(frame, "GUN DETECTED!", (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)

    for (x,y,w,h) in gun:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (255,0,0), 2)

    cv2.imshow('Gun Detect', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

if gun_exist:
    print("Gun Detected at:", datetime.datetime.now())
else:
    print("No Gun Detected at:", datetime.datetime.now())