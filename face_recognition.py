import cv2 as cv
import os
import numpy as np

haar_cascade = cv.CascadeClassifier("haar_face.xml")
people = ["Bruce_Li"]
photos_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Photos")

# features = np.load("features.npy", allow_pickle=True)
# labels = np.load("labels.npy", allow_pickle=True)

face_recognizer = cv.face.LBPHFaceRecognizer_create()
face_recognizer.read("face_trained.yml")

img = cv.imread(os.path.join(photos_dir, "val", "Bruce_Li", "1.jpg"))
#img = cv.imread(r"C:\projects\OpenCv\Photos\nanduvasudevan-portrait.jpg")
#img = cv.imread(r"C:\projects\OpenCv\Photos\susanne906-portrait.jpg")


gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

for (x, y, w, h) in faces_rect:
    faces_roi = gray[y:y+h, x:x+w]

    label, confidence = face_recognizer.predict(faces_roi)
    print(f"Label = {people[label]} with a confidence of {confidence}")

    cv.putText(img, str(people[label]), (20, 20), cv.FONT_HERSHEY_COMPLEX, 1.0, (0, 255, 0), thickness=2)
    cv.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), thickness=2)

cv.imshow("Detected Face", img)
cv.waitKey(0)