from ultralytics import YOLO
import cv2

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Error: Webcam not detected!")
    exit()

print("Object Tracking Started. Press Q to quit.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot read webcam frame.")
        break

    # Detect and track objects
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml"
    )

    # Draw bounding boxes and tracking IDs
    annotated_frame = results[0].plot()

    cv2.imshow("YOLO Object Tracking", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()