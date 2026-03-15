import cv2
import json

slots = []

def click(event,x,y,flags,param):

    if event == cv2.EVENT_LBUTTONDOWN:
        slots.append((x,y))
        print("Slot added:",x,y)

def select_slots(video):

    cap = cv2.VideoCapture(video)

    ret,frame = cap.read()

    if not ret:
        print("Video not found")
        return

    cv2.namedWindow("select slots")
    cv2.setMouseCallback("select slots",click)

    print("Click parking slots")
    print("Press S to save")
    print("Press ESC to exit")

    while True:

        display = frame.copy()

        for p in slots:
            cv2.circle(display,p,6,(0,0,255),-1)

        cv2.imshow("select slots",display)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):

            with open("slots.json","w") as f:
                json.dump(slots,f)

            print("slots.json created")
            break

        if key == 27:
            print("Exited without saving")
            break

    cap.release()
    cv2.destroyAllWindows()