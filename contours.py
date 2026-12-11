import cv2 as cv
import numpy as np

img = cv.imread("Photos/nanduvasudevan-portrait.jpg")

blank = np.zeros((500, 500, 3), dtype='uint8')

blank[:] = 0,255,0
#cv.imshow("Green", blank)

# blur = cv.GaussianBlur(img, (7, 7), cv.BORDER_DEFAULT)
# cv.imshow("Gray", blur)

# canny = cv.Canny(blur, 125, 175)
# cv.imshow("Canny", canny)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

ret, thresh = cv.threshold(gray, 125, 255, cv.THRESH_BINARY)
cv.imshow("Thresh", thresh)

contours, hierarchies = cv.findContours(thresh, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)
print(f"{len(contours)}")

cv.drawContours(blank, contours, -1, (0,0,255), 1)
cv.imshow("Contours", blank)

cv.waitKey(0)