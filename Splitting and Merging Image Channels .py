import numpy as np
import cv2 as cv

img = cv.imread('anhchuoivang.jpg')
b,g,r = cv.split(img)

cv.imshow("Blue", b)
cv.imshow("Xanh:",g)
cv.imshow("Red",r)
cv.imwrite("ChuoiBlue.jpg", b)
cv.imwrite("ChuoiGreen.jpg",g)
cv.imwrite("ChuoiRed.jpg",r)

chuoixamblue = cv.imread('ChuoiBlue.jpg',0)
chuoixamgreen = cv.imread('ChuoiGreen.jpg',0)
chuoixamred = cv.imread('ChuoiRed.jpg',0)
mergedchuoi = cv.merge((chuoixamblue,chuoixamgreen,chuoixamred))
cv.imshow("Merged Image", mergedchuoi)

cv.waitKey(0)
cv.destroyAllWindows()