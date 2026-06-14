import cv2
import mediapipe as mp
import pyautogui

# Webcam
cap = cv2.VideoCapture(0)

# Hand detector
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)

# Screen size
screen_w, screen_h = pyautogui.size()

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:

            # Index fingertip (landmark 8)
            index_tip = hand.landmark[8]

            x = int(index_tip.x * w)
            y = int(index_tip.y * h)

            # Draw point
            cv2.circle(frame, (x, y), 10, (0, 255, 0), -1)

            # Convert camera coords to screen coords
            screen_x = int(index_tip.x * screen_w)
            screen_y = int(index_tip.y * screen_h)

            pyautogui.moveTo(screen_x, screen_y)

    cv2.imshow("Hand Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()