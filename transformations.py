import cv2 as cv
import numpy as np

img = cv.imread("Photos/nanduvasudevan-portrait.jpg")

def translate(ing, x, y):
    transMat = np.float32([[1,0,x], [0,1,y]])
    dimensions = (img.shape[0], img.shape[1])

    return cv.warpAffine(ing, transMat, dimensions)

translated = translate(img, 100, 100)
cv.imshow("Img", translated)

cv.waitKey(0)