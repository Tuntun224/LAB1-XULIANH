import numpy as np
import cv2 as cv


img = cv.imread("sieunhannhen.jpg")
assert img is not None, "file could not be read, check with os.path.exists()"

# hiển thị ảnh
cv.imshow("Image", img)
cv.waitKey(0)
cv.destroyAllWindows()

# truy cập pixel
px = img[100, 100]
print(px)

# truy cập giá trị theo kênh
blue = img[100, 200, 0]
green = img[100, 200, 1]
red = img[100, 200, 2]
print("Blue: {}, Green: {}, Red: {}".format(blue, green, red))

#modify pixel
px1 = img[90,90]
print(px1)

img [90,90] = [255,254,253]
print(px1)