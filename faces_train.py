import cv2 as cv
import os
import numpy as np

people = ["Bruce_Li"]
photos_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Photos")

haar_cascade = cv.CascadeClassifier("haar_face.xml")

def create_train():
    features = []
    labels = []

    for person in people:
        path = os.path.join(photos_dir, person)
        label = people.index(person)

        for img in os.listdir(path):
            img_path = os.path.join(path, img)

            img_array = cv.imread(img_path)
            gray = cv.cvtColor(img_array, cv.COLOR_BGR2GRAY)

            faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

            for (x, y, w, h) in faces_rect:
                faces_roi = gray[y:y+h, x:x+w]
                features.append(faces_roi)
                labels.append(label)

    return features, labels

features, labels = create_train()
print("Training done ---------------------")
print(f"Length of features = {len(features)}")
print(f"Length of labels = {len(labels)}")

face_recognizer = cv.face.LBPHFaceRecognizer_create()
face_recognizer.train(features, np.array(labels))
face_recognizer.save("face_trained.yml")
np.save("features.npy", np.array(features, dtype=object))
np.save("labels.npy", np.array(labels, dtype=object))