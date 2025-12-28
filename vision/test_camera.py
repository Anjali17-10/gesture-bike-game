import cv2

# Try DirectShow first
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Optional: give camera time to warm up
import time
time.sleep(1)

if not cap.isOpened():
    print("❌ Camera not opening")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Frame not received")
        break

    # Resize for display
    frame = cv2.resize(frame, (640, 480))
    cv2.imshow("Webcam Test", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

