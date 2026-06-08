import cv2
import mediapipe as mp
import serial
import time

# Nota: Asegúrate de tener instalado OpenCV, MediaPipe y pySerial:

# CONEXION ARDUINO
arduino = serial.Serial('/dev/ttyUSB0', 9600)
time.sleep(2)

# MEDIAPIPE
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()

mp_draw = mp.solutions.drawing_utils

# CAMARA
cap = cv2.VideoCapture(0)

while True:

    success, img = cap.read()

    if not success:
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(img_rgb)

    dedo_arriba = False

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                img,
                handLms,
                mp_hands.HAND_CONNECTIONS
            )

            # Punta dedo índice
            tip = handLms.landmark[8]

            # Parte inferior dedo índice
            base = handLms.landmark[6]

            # Si la punta está más arriba
            if tip.y < base.y:
                dedo_arriba = True

    # ENVIAR A ARDUINO
    if dedo_arriba:
        arduino.write(b'1')
        cv2.putText(img, "LED ON", (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0,255,0), 2)
    else:
        arduino.write(b'0')
        cv2.putText(img, "LED OFF", (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0,0,255), 2)

    cv2.imshow("Vision Arduino", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()