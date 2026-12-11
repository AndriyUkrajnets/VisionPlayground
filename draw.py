import cv2 as cv
import numpy as np

blank = np.zeros((500, 500, 3), dtype='uint8')

# cv.imshow("Blank", blank)

# blank[:] = 0,255,0
# cv.imshow("Green", blank)

# blank[200:300, 300:400] = 255,0,0
cv.rectangle(blank, (0, 0), (255, 255), (0,255,0), thickness=2)
cv.imshow("Green", blank)

cv.waitKey(0)