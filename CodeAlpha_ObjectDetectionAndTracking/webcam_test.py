
import cv2

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Error: Webcam not detected!")
else:
    print("Webcam started. Press Q to quit.")

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Cannot read webcam frame.")
            break

        cv2.imshow("Webcam Test", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()
