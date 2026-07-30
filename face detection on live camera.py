import cv2

haar_cascade = cv2.CascadeClassifier(
    "C:/Users/skama/OneDrive/Desktop/Face Detection/haarcascade_frontalface_default.xml"
)

cam = cv2.VideoCapture(0)

while True:
    _, img = cam.read()

    grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = haar_cascade.detectMultiScale(grayImg, 1.3, 4)

    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), (0,255,0), 2)

    cv2.imshow("Face Detection", img)

    key = cv2.waitKey(10)

    if key == 27 or key == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
