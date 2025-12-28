import cv2
import mediapipe as mp
from collections import deque

# ================== SETUP ==================

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

pose = mp_pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

cap = cv2.VideoCapture(0)

# ================== SMOOTHING BUFFERS ==================

# For LEFT / RIGHT smoothing
direction_history = deque(maxlen=7)

# For SPEED smoothing
nose_history = deque(maxlen=5)

direction = "STRAIGHT"
speed_state = "NORMAL"


def write_controls(direction, speed):
    """Write controls for the game"""
    with open("controls.txt", "w") as f:
        f.write(f"{direction} {speed}")


# ================== MAIN LOOP ==================

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(rgb)

    # Default values
    direction = "STRAIGHT"
    speed_state = "NORMAL"

    if results.pose_landmarks:
        lm = results.pose_landmarks.landmark

        left_shoulder = lm[mp_pose.PoseLandmark.LEFT_SHOULDER]
        right_shoulder = lm[mp_pose.PoseLandmark.RIGHT_SHOULDER]
        nose = lm[mp_pose.PoseLandmark.NOSE]

        # ================== LEFT / RIGHT (SMOOTHED) ==================

        shoulder_x = (left_shoulder.x + right_shoulder.x) / 2

        # store recent positions
        direction_history.append(shoulder_x)

        avg_x = sum(direction_history) / len(direction_history)

        if avg_x < 0.48:
           direction = "LEFT"
        elif avg_x > 0.52:
           direction = "RIGHT"
        else:
          direction = "STRAIGHT"

        # ================== SPEED (SMOOTHED + DEAD ZONE) ==================

        nose_history.append(nose.y)
        avg_nose_y = sum(nose_history) / len(nose_history)

        if avg_nose_y < 0.40:
            speed_state = "FASTER"
        elif avg_nose_y > 0.60:
            speed_state = "SLOWER"
        else:
            speed_state = "NORMAL"

        # Draw skeleton
        mp_drawing.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    # ================== SEND DATA TO GAME ==================
    write_controls(direction, speed_state)

    # ================== DISPLAY ==================
    cv2.putText(frame, f"Direction: {direction}", (30, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"Speed: {speed_state}", (30, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    cv2.imshow("Gesture Bike Control", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
