import cv2

# Load image
image = cv2.imread("sample.jpg")

if image is None:
    print("Error: sample.jpg not found.")
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    edges = cv2.Canny(gray, 100, 200)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        if cv2.contourArea(contour) > 100:
            x,y,w,h = cv2.boundingRect(contour)
            cv2.rectangle(image,(x,y),(x+w, y+h), (0,0,255), 2)

            cv2.imshow("Defect Detection", image)
            cv2.waitKey(0)
            cv2.destroyAllwindows()    