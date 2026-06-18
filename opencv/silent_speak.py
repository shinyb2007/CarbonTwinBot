# SilentSpeak - Communication Assistant for Hearing-Impaired Users

import cv2
import mediapipe as mp
import numpy as np
import time


mp_hands = mp.solutions.hands
mp_face = mp.solutions.face_mesh

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

face_mesh = mp_face.FaceMesh(
    max_num_faces=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

message = ""

last_gesture_time = 0
gesture_delay = 1.5

fist_start = None

nose_history_x = []
nose_history_y = []

# Finger Counter

def count_fingers(hand_landmarks):

    tips = [4, 8, 12, 16, 20]
    fingers = []

    # Thumb
    if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other Fingers
    for tip in tips[1:]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip-2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers

# Gesture Recognition

def get_hand_gesture(fingers):

    if fingers == [0,1,1,1,1]:
        return "HELLO"

    elif fingers == [0,0,0,0,0]:
        return "STOP"

    elif fingers == [1,0,0,0,0]:
        return "GOOD"

    elif fingers == [0,1,1,0,0]:
        return "FRIEND"

    elif fingers == [0,1,0,0,0]:
        return "ATTENTION"

    return None

# Main Loop

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    hand_results = hands.process(rgb)
    face_results = face_mesh.process(rgb)

    current_time = time.time()

    detected_gesture = ""

    # FACE GESTURES

    if face_results.multi_face_landmarks:

        face = face_results.multi_face_landmarks[0]

        nose = face.landmark[1]

        nx = int(nose.x * w)
        ny = int(nose.y * h)

        cv2.circle(frame, (nx, ny), 5, (0,255,0), -1)

        nose_history_x.append(nx)
        nose_history_y.append(ny)

        if len(nose_history_x) > 20:
            nose_history_x.pop(0)
            nose_history_y.pop(0)

        if len(nose_history_x) >= 20:

            x_range = max(nose_history_x) - min(nose_history_x)
            y_range = max(nose_history_y) - min(nose_history_y)

            # Head Shake = NO
            if x_range > 60 and current_time-last_gesture_time > gesture_delay:

                message += " NO"
                last_gesture_time = current_time
                nose_history_x.clear()
                nose_history_y.clear()

            # Head Nod = YES
            elif y_range > 45 and current_time-last_gesture_time > gesture_delay:

                message += " YES"
                last_gesture_time = current_time
                nose_history_x.clear()
                nose_history_y.clear()

    # HAND GESTURES

    if hand_results.multi_hand_landmarks:

        hand = hand_results.multi_hand_landmarks[0]

        mp.solutions.drawing_utils.draw_landmarks(
            frame,
            hand,
            mp_hands.HAND_CONNECTIONS
        )

        fingers = count_fingers(hand)

        gesture = get_hand_gesture(fingers)

        if gesture:
            detected_gesture = gesture

            if current_time-last_gesture_time > gesture_delay:

                message += " " + gesture
                last_gesture_time = current_time

        # Fist Hold = Clear

        if fingers == [0,0,0,0,0]:

            if fist_start is None:
                fist_start = time.time()

            elapsed = time.time() - fist_start

            cv2.putText(
                frame,
                f"Clear in {2-elapsed:.1f}",
                (20,120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,0,255),
                2
            )

            if elapsed >= 2:

                message = ""
                fist_start = None

        else:
            fist_start = None

    # UI
   

    cv2.rectangle(frame, (0,0), (w,80), (40,40,40), -1)

    cv2.putText(
        frame,
        "SilentSpeak",
        (20,35),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255,255,255),
        2
    )

    cv2.putText(
        frame,
        f"Gesture: {detected_gesture}",
        (20,70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0,255,255),
        2
    )

    cv2.rectangle(frame, (10,h-120), (w-10,h-10), (0,0,0), -1)

    cv2.putText(
        frame,
        "Message:",
        (20,h-80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0,255,0),
        2
    )

    display_text = message[-60:]

    cv2.putText(
        frame,
        display_text,
        (20,h-35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.imshow("SilentSpeak", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()