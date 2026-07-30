import cv2

img = cv2.imread("C:/Users/skama/OneDrive/Desktop/Face Detection/kphoto.jpg")

gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

haar_cascade = cv2.CascadeClassifier(
    "C:/Users/skama/OneDrive/Desktop/Face Detection/haarcascade_frontalface_default.xml"
)

faces_rect = haar_cascade.detectMultiScale(gray_img, 1.1,2)

for (x, y, w, h) in faces_rect:
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 225, 0), 2)

cv2.imshow("Detected Faces", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
