import cv2
import numpy as np
import serial
import time

# ===== CONFIGURATION =====
arduino_port = "COM7"
baud_rate = 115200

frameWidth = 320
frameHeight = 240

smoothFactor = 0.2
currentPan = 90
currentTilt = 90

# ===== LOAD FACE DETECTION MODEL =====
print("Loading face detector...")
net = cv2.dnn.readNetFromCaffe(
    "deploy.prototxt",
    "res10_300x300_ssd_iter_140000.caffemodel"
)
print("Face model loaded.")

# ===== CONNECT TO ARDUINO =====
try:
    arduino = serial.Serial(arduino_port, baud_rate)
    time.sleep(2)
    print("Connected to Arduino.")
except Exception as e:
    print("Error connecting to Arduino:", e)
    exit()

# ===== OPEN DROIDCAM/OBS USB CAMERA =====
# Try camera index 0 first. If not working, change to 1 or 2.
cap = cv2.VideoCapture(1)

if not cap.isOpened():
    print("Error: Could not open DroidCam USB/OBS webcam.")
    exit()

print("USB camera stream opened.")

# ===== MAIN LOOP =====
while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera frame error.")
        continue

    small = cv2.resize(frame, (frameWidth, frameHeight))

    blob = cv2.dnn.blobFromImage(
        cv2.resize(small, (300, 300)),
        1.0,
        (300, 300),
        (104.0, 177.0, 123.0)
    )

    net.setInput(blob)
    detections = net.forward()

    h, w = small.shape[:2]
    face_found = False

    for i in range(0, detections.shape[2]):
        confidence = detections[0, 0, i, 2]
        if confidence > 0.5:
            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            (x1, y1, x2, y2) = box.astype("int")

            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            faceX, faceY = cx, cy
            face_found = True

            cv2.rectangle(small, (x1, y1), (x2, y2), (0, 255, 0), 2)
            break

    if face_found:
        targetPan = int(np.interp(faceX, [0, w], [180, 0]))
        targetTilt = int(np.interp(faceY, [0, h], [0, 180]))

        currentPan += smoothFactor * (targetPan - currentPan)
        currentTilt += smoothFactor * (targetTilt - currentTilt)

        try:
            arduino.write(f"{int(currentPan)} {int(currentTilt)}\n".encode())
        except:
            pass

        print(f"Face at: {faceX}, {faceY}")

    else:
        print("No face detected")

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
