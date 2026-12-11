import cv2 as cv
import matplotlib.pyplot as plt

img = cv.imread("Photos/zairagamidova-mountains.jpg")

#Simple threshholding
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
thresh, thresh_img = cv.threshold(gray, 150, 255, cv.THRESH_BINARY)
cv.imshow("Simple Thresh", thresh_img)

thresh, thresh_inv = cv.threshold(gray, 150, 255, cv.THRESH_BINARY_INV)
cv.imshow("Simple Thresh Inverse", thresh_inv)

adaptive_thresh = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_MEAN_C, cv.THRESH_BINARY, 11, 3)
cv.imshow("Adaptive Thresh", adaptive_thresh)

adaptive_thresh_gauss = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, 11, 3)
cv.imshow("Adaptive Thresh Gaussian", adaptive_thresh_gauss)

cv.waitKey(0)