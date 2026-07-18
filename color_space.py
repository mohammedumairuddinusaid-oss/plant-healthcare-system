import cv2 
import matplotlib.pyplot as plt
img=cv2.imread("cleaf.jpg")
rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
print(rgb.shape)
plt.imshow(rgb)
plt.show()
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
print(gray.shape)
plt.imshow(gray)
plt.show()
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
print(hsv.shape)
plt.imshow(hsv)
plt.show()


