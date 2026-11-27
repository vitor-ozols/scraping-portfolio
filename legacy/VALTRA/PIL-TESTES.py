import cv2

image = cv2.imread("0.png")
height, width, channels = image.shape
print(height, width)

cx = [709]
cy = [2083]

for x,y in zip(cx, cy):
    print(x,y)
    cv2.rectangle(image, (x, y), (x + 30, y + 30), (36, 255, 12), 5)

cv2.imshow('image', cv2.resize(image, (0, 0), fx=0.3, fy=0.30))
cv2.waitKey()
