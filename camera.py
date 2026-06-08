import cv2

cap = cv2.VideoCapture(0)  # probar 0,1,2,3

while True:
    ret, frame = cap.read()

    if not ret:
        print("No se pudo abrir")
        break

    cv2.imshow("Camara", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()