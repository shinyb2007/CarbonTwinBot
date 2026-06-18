import cv2
import mediapipe as mp
import numpy as np

# MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

canvas = np.zeros((480, 640, 3), dtype=np.uint8)

prev_x, prev_y = None, None

# Create HSV Donut Wheel
wheel_size = 180
outer_r = 70
inner_r = 35

wheel = np.zeros((wheel_size, wheel_size, 3), dtype=np.uint8)

center = wheel_size // 2

for y in range(wheel_size):
    for x in range(wheel_size):

        dx = x - center
        dy = y - center

        r = np.sqrt(dx * dx + dy * dy)

        if inner_r < r < outer_r:

            angle = (np.degrees(np.arctan2(dy, dx)) + 360) % 360

            hsv = np.uint8([[[angle / 2, 255, 255]]])
            bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)[0][0]

            wheel[y, x] = bgr

current_color = (0, 255, 0)

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    if canvas.shape[:2] != frame.shape[:2]:
        canvas = np.zeros_like(frame)

    # Overlay Color Wheel

    roi = frame[10:10 + wheel_size, 10:10 + wheel_size]

    mask = cv2.cvtColor(wheel, cv2.COLOR_BGR2GRAY)

    roi[mask > 0] = wheel[mask > 0]

    frame[10:10 + wheel_size, 10:10 + wheel_size] = roi

    # Current Color Indicator
    cv2.circle(frame, (230, 90), 25, current_color, -1)
    cv2.circle(frame, (230, 90), 27, (255,255,255), 2)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:

        hand = results.multi_hand_landmarks[0]

        lm = []

        for landmark in hand.landmark:
            lm.append(
                (
                    int(landmark.x * w),
                    int(landmark.y * h)
                )
            )

        # Finger States

        thumb_up = lm[4][0] > lm[3][0]
        index_up = lm[8][1] < lm[6][1]
        middle_up = lm[12][1] < lm[10][1]
        ring_up = lm[16][1] < lm[14][1]
        pinky_up = lm[20][1] < lm[18][1]

        x, y = lm[8]

        # Pick Color From Wheel

        wx = x - 10
        wy = y - 10

        if 0 <= wx < wheel_size and 0 <= wy < wheel_size:

            if np.any(wheel[wy, wx] != 0):
                current_color = tuple(
                    int(v) for v in wheel[wy, wx]
                )

        # Draw Mode
        if (index_up and
            not middle_up and
            not ring_up and
            not pinky_up):

            cv2.putText(
                frame,
                "DRAW",
                (10,250),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

            if prev_x is None:
                prev_x, prev_y = x, y

            cv2.line(
                canvas,
                (prev_x, prev_y),
                (x, y),
                current_color,
                5
            )

            prev_x, prev_y = x, y

        #  Pause Mode
        elif (thumb_up and
              index_up and
              middle_up and
              ring_up and
              pinky_up):

            cv2.putText(
                frame,
                "PAUSE",
                (10,250),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,255),
                2
            )

            prev_x = None
            prev_y = None

        # Clear Mode
        elif (not thumb_up and
              not index_up and
              not middle_up and
              not ring_up and
              not pinky_up):

            cv2.putText(
                frame,
                "CLEAR",
                (10,250),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                2
            )

            canvas[:] = 0

            prev_x = None
            prev_y = None

        else:
            prev_x = None
            prev_y = None

    else:
        prev_x = None
        prev_y = None

    output = cv2.add(frame, canvas)

    cv2.imshow(
        "HSV Donut Wheel Drawing",
        output
    )

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()