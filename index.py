import cv2

# Load image
img = cv2.imread('sample.jpg')

# Example bounding box (x, y, w, h)
x, y, w, h = 50, 50, 200, 100
cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

# Draw arrows for width
cv2.arrowedLine(img, (x, y+h+20), (x+w, y+h+20), (255, 0, 0), 2)

# Annotate width
cv2.putText(img, f"Width: {w}px", (x + w//3, y+h+50),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

cv2.imshow("Annotated Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
