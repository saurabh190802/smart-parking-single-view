import cv2
import argparse
import time

from utils import load_slots, draw_slots

import detect_yolo
import detect_ssd


def run(video,model):

    cap = cv2.VideoCapture(video)

    slots = load_slots()

    total_frames = 0
    total_time = 0

    while True:

        ret,frame = cap.read()

        if not ret:
            break

        start = time.time()

        if model == "yolo":
            cars = detect_yolo.detect(frame)

        else:
            cars = detect_ssd.detect(frame)

        end = time.time()

        total_time += (end-start)
        total_frames += 1

        frame = draw_slots(frame,slots,cars)

        cv2.imshow(model.upper()+" detection",frame)

        if cv2.waitKey(1)==27:
            break

    cap.release()
    cv2.destroyAllWindows()

    fps = total_frames / total_time

    print(model,"FPS:",fps)

    return fps

run("data/parking.mp4","ssd")