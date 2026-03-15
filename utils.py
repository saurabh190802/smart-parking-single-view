import cv2
import json

def save_slots(slots):
    with open("slots.json","w") as f:
        json.dump(slots,f)

def load_slots():
    with open("slots.json","r") as f:
        return json.load(f)

def draw_slots(frame, slots, occupied_points):

    occupied = 0

    for (x,y) in slots:

        status = "free"

        for (x1,y1,x2,y2) in occupied_points:

            if x1 < x < x2 and y1 < y < y2:
                status = "occupied"

        color = (0,255,0)

        if status == "occupied":
            color = (0,0,255)
            occupied += 1

        cv2.circle(frame,(x,y),8,color,-1)

    free = len(slots) - occupied

    cv2.putText(frame,
                f"Free:{free} Occupied:{occupied}",
                (40,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,255,255),
                2)

    return frame