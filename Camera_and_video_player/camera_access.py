import cv2
camera_capture = cv2.VideoCapture(0)# Video capture is a class for capturing a video , 0 stands for camera

if not camera_capture.isOpened():
    print("The file you are trying to open is not avaliable")
    exit()

while True:
    status,frame = camera_capture.read()#status checks if thir is a frame to show if their is no frame the video has ended
    if status == False:
        print("The video has ended")
        break
    cv2.imshow("video",frame)
    
    #exiting the video if "q" is presssed
    if cv2.waitKey(25) & 0xFF == ord("q"):#25 stands for waiting for 25 miliseconds
        print("You have ended the video")
        break

camera_capture.release()

cv2.destroyAllWindows()




















