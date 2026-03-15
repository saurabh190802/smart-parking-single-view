import cv2

config = "models/ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt"
weights = "models/frozen_inference_graph.pb"

net = cv2.dnn_DetectionModel(weights,config)

net.setInputSize(320,320)
net.setInputScale(1.0/127.5)
net.setInputMean((127.5,127.5,127.5))
net.setInputSwapRB(True)

def detect(frame):

    classIds, confs, bbox = net.detect(frame,confThreshold=0.5)

    cars = []

    if len(classIds) != 0:

        for classId,box in zip(classIds.flatten(),bbox):

            if classId == 3:  # car in COCO

                x,y,w,h = box

                cars.append((x,y,x+w,y+h))

    return cars