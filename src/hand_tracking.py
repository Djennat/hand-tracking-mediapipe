import cv2
import mediapipe as mp

# Charger la vidéo
cap = cv2.VideoCapture("videohand.mp4")  # Remplace par le chemin de ta vidéo

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
hand_draw = mp.solutions.drawing_utils

while True:
    st, frame = cap.read()
    if not st:
        break

    # Convertir BGR -> RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Détection
    h = hands.process(rgb_frame)

    if h.multi_hand_landmarks:
        for hand in h.multi_hand_landmarks:
            hand_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    cv2.imshow('Hand Detection', frame)
    if cv2.waitKey(25) & 0xFF == ord("x"):
        break

cap.release()
cv2.destroyAllWindows()
