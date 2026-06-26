import cv2
import mediapipe as mp

# ============================
# MediaPipe Hands
# ============================
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils


# ============================
# Fungsi mendeteksi jari terbuka
# ============================
def get_fingers_up(hand_landmarks):
    fingers = []

    # Landmark ujung jari
    tips = [4, 8, 12, 16, 20]

    # Ibu jari (sementara diabaikan)
    fingers.append(0)

    # Telunjuk, Tengah, Manis, Kelingking
    for tip in tips[1:]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers


# ============================
# Kamera
# ============================
cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Mirror supaya seperti webcam
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    blur_on = False

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            fingers = get_fingers_up(hand_landmarks)

            # Gesture ✌️
            if fingers == [0, 1, 1, 0, 0]:
                blur_on = True

    # Blur jika gesture ✌️
    if blur_on:
        frame = cv2.GaussianBlur(frame, (61, 61), 0)


    cv2.imshow("Gesture Blur AI", frame)

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()