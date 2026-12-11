import cv2 as cv
import numpy as np

img = cv.imread("Photos/nanduvasudevan-portrait.jpg")

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray", gray)

hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow("HSV", hsv)

cv.waitKey(0)