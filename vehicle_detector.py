from ultralytics import YOLO
import cv2
import os

model = YOLO("yolov8n.pt")

def detect_vehicles(image_path):

    results = model(image_path)
    results = model(image_path, conf=0.6)

    counts = {
        "cars": 0,
        "bikes": 0,
        "trucks": 0,
        "buses": 0,
        "persons": 0
    }

    image = cv2.imread(image_path)

    for result in results:

        for box in result.boxes:

            cls = int(box.cls[0])

            label = model.names[cls]
            print("Detected:", label)

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                image,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

            if label == "car":
                counts["cars"] += 1

            elif label == "motorcycle":
                counts["bikes"] += 1

            elif label == "truck":
                counts["trucks"] += 1

            elif label == "bus":
                counts["buses"] += 1

            elif label == "person":
                counts["persons"] += 1

    output_path = os.path.join(
        "static",
        "uploads",
        "detected.jpg"
    )

    cv2.imwrite(output_path, image)

    return counts