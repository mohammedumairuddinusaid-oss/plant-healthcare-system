import cv2

img = cv2.imread("cleaf.jpg")

print(type(img))
print(img.shape)
print(img.ndim)
print(img.size)
print(img.dtype)