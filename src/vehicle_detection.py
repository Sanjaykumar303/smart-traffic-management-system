from ultralytics import YOLO
import cv2
import random
from signal_controller import generate_signal
from emergency_detection import check_emergency

model = YOLO("yolov8m.pt")

image_path = r"C:\Users\NISHANTH\OneDrive\Desktop\ai traffic\data\images\new iage.png"

img = cv2.imread(image_path)

if img is None:
    print("Error loading image")
    exit()

h, w, _ = img.shape

tile_size = 640
overlap = 160

vehicle_classes = ["car","bus","truck","motorcycle","ambulance"]

vehicle_weights = {
    "motorcycle":1,
    "car":2,
    "bus":4,
    "truck":5,
    "ambulance":10
}

detections = []

print("Starting detection...")



for y in range(0,h,tile_size-overlap):
    for x in range(0,w,tile_size-overlap):

        tile = img[y:y+tile_size, x:x+tile_size]

        if tile.shape[0] < 50 or tile.shape[1] < 50:
            continue

        results = model(tile,conf=0.35,imgsz=1280,verbose=False)

        for r in results:
            if r.boxes is None:
                continue

            for box in r.boxes:

                cls_id = int(box.cls[0])
                label = model.names[cls_id]

                if label in vehicle_classes:

                    x1,y1,x2,y2 = map(int,box.xyxy[0])

                    x1 += x
                    x2 += x
                    y1 += y
                    y2 += y

                    detections.append((x1,y1,x2,y2,label))


# ---------------- REMOVE DUPLICATES ----------------

boxes=[]
scores=[]

for (x1,y1,x2,y2,label) in detections:
    boxes.append([x1,y1,x2-x1,y2-y1])
    scores.append(1)

indices=cv2.dnn.NMSBoxes(boxes,scores,0.3,0.4)

filtered=[]

if len(indices)>0:
    for i in indices.flatten():
        filtered.append(detections[i])

detections=filtered


# ---------------- LANE WEIGHT CALCULATION ----------------

lane_weights={
"Lane A":0,
"Lane B":0,
"Lane C":0,
"Lane D":0
}

for (x1,y1,x2,y2,label) in detections:

    cx=(x1+x2)//2
    cy=(y1+y2)//2

    if cy < h//2 and cx>w//3 and cx<2*w//3:
        lane="Lane A"

    elif cy>=h//2 and cx>w//3 and cx<2*w//3:
        lane="Lane C"

    elif cx>=2*w//3:
        lane="Lane B"

    else:
        lane="Lane D"

    lane_weights[lane]+=vehicle_weights[label]

    cv2.rectangle(img,(x1,y1),(x2,y2),(0,255,0),2)

    cv2.putText(img,label,(x1,y1-5),
                cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)


# ---------------- GRID ----------------

cv2.line(img,(w//3,0),(w//3,h),(255,0,0),2)
cv2.line(img,(2*w//3,0),(2*w//3,h),(255,0,0),2)
cv2.line(img,(0,h//2),(w,h//2),(255,0,0),2)


display=cv2.resize(img,(1200,700))

cv2.imshow("Traffic Detection",display)

cv2.waitKey(0)
cv2.destroyAllWindows()


# ---------------- WAITING TIME ----------------

waiting_times = {
"Lane A": random.randint(5,30),
"Lane B": random.randint(5,30),
"Lane C": random.randint(5,30),
"Lane D": random.randint(5,30)
}

print("\nLane Traffic Weights")

for lane,weight in lane_weights.items():
    print(lane,":",weight)

print("\nLane Waiting Times")

for lane,time in waiting_times.items():
    print(lane,":",time,"seconds")


# ---------------- EMERGENCY CHECK ----------------

emergency_lane = check_emergency(detections, h, w)


# ---------------- SIGNAL GENERATION ----------------

generate_signal(lane_weights, waiting_times, emergency_lane)