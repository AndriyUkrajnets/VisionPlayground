import cv2 as cv
import numpy as np

img = cv.imread("Photos/zairagamidova-mountains.jpg")

#Laplasian
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
lap = cv.Laplacian(gray, cv.CV_64F)
lap = np.uint8(np.absolute(lap))
cv.imshow("Laplacian", lap)

#Sobel
sobelx = cv.Sobel(gray, cv.CV_64F, 1, 0)
sobely = cv.Sobel(gray, cv.CV_64F, 0, 1)
combined_sobel = cv.bitwise_or(np.uint8(np.absolute(sobelx)), np.uint8(np.absolute(sobely)))
cv.imshow("Sobel X", sobelx)
cv.imshow("Sobel Y", sobely)
cv.imshow("Combined Sobel", combined_sobel)

combined_sobel = cv.bitwise_or(np.uint8(np.absolute(sobelx)), np.uint8(np.absolute(sobely)))
cv.imshow("Combined Sobel", combined_sobel)

cv.waitKey(0)