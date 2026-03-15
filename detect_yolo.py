from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect(frame):

    results = model(frame)

    cars = []

    for r in results:

        for box in r.boxes:

            cls = int(box.cls)

            if cls == 2:  # car class

                x1,y1,x2,y2 = map(int,box.xyxy[0])

                cars.append((x1,y1,x2,y2))

    return cars