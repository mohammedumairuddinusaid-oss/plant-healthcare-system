import matplotlib.pyplot as plt
import cv2

img=cv2.imread("cleaf.jpg")
rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
Resize=cv2.resize(rgb,(500,500))
#drawing
output=Resize.copy()
rectangle=cv2.rectangle(output,(150,150),(400,400),(0,255,0),2)
circle=cv2.circle(output,(250,250),100,(255,0,0),2)
line=cv2.line(output,(150,150),(400,400),(0,0,255),2)
text=cv2.putText(output,"Plant Health Check",(250,250),cv2.FONT_HERSHEY_SIMPLEX,1,(100,100,100),2)
plt.imshow(output)
plt.show()