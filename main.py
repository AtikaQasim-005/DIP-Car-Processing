import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# GrayScale

img = cv2.imread('images/132.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite('output/132_gray.jpg', gray)

# Binary

img2 = cv2.imread('images/1051.jpg')
_, binary = cv2.threshold(img2, 127, 255, cv2.THRESH_BINARY)
cv2.imwrite('output/1051_binary.jpg', binary)


# Resized

img = cv2.imread('images/167.jpg')
resized = cv2.resize(img, (128, 128))
cv2.imwrite('output/167_resized.jpg', resized)

#  Sharpening

img = cv2.imread('images/1003.jpg')
kernel = np.array([[0, -1, 0], [-1, 5,-1], [0, -1, 0]])
sharpened = cv2.filter2D(img, -1, kernel)
cv2.imwrite('output/1003_sharpened.jpg', sharpened)

#  Smoothing

img = cv2.imread('images/1014.jpg')
smoothed = cv2.GaussianBlur(img, (5,5), 0)
cv2.imwrite('output/1014_smoothed.jpg', smoothed)

#  Histogram Equalization

img = cv2.imread('images/1011.jpeg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
equalized = cv2.equalizeHist(gray)
cv2.imwrite('output/1011_equalized.jpeg', equalized)

#  Erosion

img = cv2.imread('images/308.jpg')
binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)[1]
kernel_erode = np.ones((5,5), np.uint8)
eroded = cv2.erode(binary, kernel_erode, iterations=1)
cv2.imwrite('output/308_eroded.jpg', eroded)

#  Dilation

img = cv2.imread('images/170.jpg')
binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)[1]
kernel_dilate = np.ones((5,5), np.uint8)
dilated = cv2.dilate(binary, kernel_dilate, iterations=1)
cv2.imwrite('output/170_dilated.jpg', dilated)