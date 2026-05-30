import cv2
from ultralytics import YOLO


model = YOLO("yolov8n.pt")


TARGET_CLASSES = [0, 15, 16, 39, 43, 67, 74]


cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Error: Could not open webcam. Ensure no other app is using it.")
    exit()

print("Press 'q' to quit the video stream.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture image.")
        break

    results = model(frame, classes=TARGET_CLASSES, conf=0.5, verbose=False)


    annotated_frame = results[0].plot()


    cv2.imshow("Object Detection (Press 'q' to exit)", annotated_frame)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()