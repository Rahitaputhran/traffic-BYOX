

import cv2

url = "http://192.168.1.10:5000/video"

camera = cv2.VideoCapture(url)

while True:
    success, frame = camera.read()

    if not success:
        print("Unable to receive video")
        break

    cv2.imshow("CampusFlow Live Feed", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
