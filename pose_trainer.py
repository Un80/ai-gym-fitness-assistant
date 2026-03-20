import cv2
import mediapipe as mp
import numpy as np

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose


# -------------------------
# Angle Calculation
# -------------------------
def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(radians * 180.0 / np.pi)

    if angle > 180:
        angle = 360 - angle

    return angle


cap = cv2.VideoCapture(0)

counter = 0
stage = "UP"
feedback = ""

with mp_pose.Pose(min_detection_confidence=0.6,
                  min_tracking_confidence=0.6) as pose:

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        results = pose.process(image)

        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        h, w, _ = image.shape

        try:
            landmarks = results.pose_landmarks.landmark

            # LEFT SIDE POINTS
            hip = [landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x,
                   landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y]

            knee = [landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].x,
                    landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].y]

            ankle = [landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].x,
                     landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].y]

            shoulder = [landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,
                        landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]

            # Angles
            knee_angle = calculate_angle(hip, knee, ankle)
            back_angle = calculate_angle(shoulder, hip, knee)

            # Display knee angle
            cv2.putText(image, str(int(knee_angle)),
                        tuple(np.multiply(knee, [w, h]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                        (255, 255, 255), 2, cv2.LINE_AA)

            # -------------------------
            # REP COUNTING LOGIC
            # -------------------------
            if knee_angle > 165:
                stage = "UP"

            if knee_angle < 90 and stage == "UP":
                stage = "DOWN"
                counter += 1

            # -------------------------
            # FORM CORRECTION LOGIC
            # -------------------------
            if knee_angle > 120:
                feedback = "Go Lower!"
            elif back_angle < 150:
                feedback = "Keep Back Straight!"
            else:
                feedback = "Good Form"

        except:
            feedback = "No Person Detected"

        # -------------------------
        # UI PANEL
        # -------------------------
        cv2.rectangle(image, (0, 0), (300, 120), (0, 0, 0), -1)

        cv2.putText(image, "REPS",
                    (15, 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                    (255, 255, 255), 1)

        cv2.putText(image, str(counter),
                    (15, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 2,
                    (0, 255, 0), 2)

        cv2.putText(image, feedback,
                    (120, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (0, 0, 255) if feedback != "Good Form" else (0, 255, 0),
                    2)

        mp_drawing.draw_landmarks(image,
                                  results.pose_landmarks,
                                  mp_pose.POSE_CONNECTIONS)

        cv2.imshow('AI Fitness Trainer - Squats', image)

        if cv2.waitKey(10) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()