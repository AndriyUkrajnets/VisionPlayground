import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt

img = cv.imread("Photos/nanduvasudevan-portrait.jpg")
img1 = cv.imread("Photos/nanduvasudevan-portrait.jpg")

BLUE = [255,0,0]

px = img[100,100]
print( px )
#[157 166 200]
# accessing only blue pixel
# blue = img[100,100,0]
# print( blue )

# ball = img[280:340, 330:390]
# img[273:333, 100:160] = ball

assert img1 is not None, "file could not be read, check with os.path.exists()"
replicate = cv.copyMakeBorder(img1,10,10,10,10,cv.BORDER_REPLICATE)
reflect = cv.copyMakeBorder(img1,10,10,10,10,cv.BORDER_REFLECT)
reflect101 = cv.copyMakeBorder(img1,10,10,10,10,cv.BORDER_REFLECT_101)
wrap = cv.copyMakeBorder(img1,10,10,10,10,cv.BORDER_WRAP)
constant= cv.copyMakeBorder(img1,10,10,10,10,cv.BORDER_CONSTANT,value=BLUE)
plt.subplot(231),plt.imshow(img1,'gray'),plt.title('ORIGINAL')
plt.subplot(232),plt.imshow(replicate,'gray'),plt.title('REPLICATE')
plt.subplot(233),plt.imshow(reflect,'gray'),plt.title('REFLECT')
plt.subplot(234),plt.imshow(reflect101,'gray'),plt.title('REFLECT_101')
plt.subplot(235),plt.imshow(wrap,'gray'),plt.title('WRAP')
plt.subplot(236),plt.imshow(constant,'gray'),plt.title('CONSTANT')

plt.show()
#cv.imshow("Man", img)
#---------------------------------------------------------------

#cv.imshow("Man", img)

#to gray scale
#gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
#cv.imshow("Gray", gray)

#blur
# blur = cv.GaussianBlur(img, (7, 7), cv.BORDER_DEFAULT)
# cv.imshow("Gray", blur)

#Canny
# canny = cv.Canny(img, 175, 199)
# cv.imshow("Canny", canny)

# canny = cv.Canny(canny, 175, 199)
# cv.imshow("Canny", canny)

#Dilating the image
# dilated = cv.dilate(canny, (7, 7), iterations=1)
# cv.imshow("Dialate", dilated)

#Eroded
# eroded = cv.erode(dilated, (7, 7), iterations=1)
# cv.imshow("Eroded", eroded)

cv.waitKey(0)