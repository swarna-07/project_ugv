import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

url = "http://192.168.137.110:8080/video"   # mobile camera IP
cap = cv2.VideoCapture(url)

latest_alert = "No Weapon Detected"

# weapon classes
WEAPON_CLASSES = ["knife"]

def generate_frames():
    global latest_alert

    while True:

        success, frame = cap.read()

        if not success:
            continue

        # YOLO detection
        results = model(frame, conf=0.5)

        names = model.names
        weapon_found = False

        for r in results:
            for box in r.boxes:

                cls = int(box.cls[0])
                object_name = names[cls]

                # alert only for weapon
                if object_name in WEAPON_CLASSES:
                    latest_alert = "⚠ WEAPON DETECTED: " + object_name
                    weapon_found = True

        if not weapon_found:
            latest_alert = "No Weapon Detected"

        # draw bounding boxes
        annotated_frame = results[0].plot()

        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')