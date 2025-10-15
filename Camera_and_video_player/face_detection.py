import cv2
camera_capture = cv2.VideoCapture(0)
haarcascade_file = "haarcascade_frontalface_default.xml"

if not camera_capture.isOpened():
    print("The video could not be found")
    exit() 

while True:
    status,frame = camera_capture.read()
    if status == False:
        print("The video has ended")
        break
    cv2.imshow("camera",frame)

    if cv2.waitKey(25) & 0xFF == ord("c"):
        print("you have closed the camrera recording")
        break

camera_capture.release()
cv2.destroyAllWindows()
