import cv2 as cv

img = cv.imread("Photos/nanduvasudevan-portrait.jpg")

cv.imshow("Man", img)

cv.waitKey(0)

# capture = cv.VideoCapture("Videos/Video_1.mp4")

# while True:
#     isTrue, frame = capture.read()

#     cv.imshow("Video", frame)

#     if cv.waitKey(20) & 0xFF==ord('d'):
#         break

# capture.release()
# cv.westroyAllWindows
