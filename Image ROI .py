import numpy as np
import cv2 as cv

img = cv.imread('anhdabong.jpg')
print(img.shape)


# ROI
ball = img[180:250, 370:450]
cv.imshow("Ball", ball)
cv.waitKey(0)
cv.destroyAllWindows()

img[250:320 ,420:500] = ball
cv.imshow("Image", img)
cv.waitKey(0)
cv.destroyAllWindows()