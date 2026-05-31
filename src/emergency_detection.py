# emergency_vehicle.py

def check_emergency(detections, h, w):

    for (x1, y1, x2, y2, label) in detections:

        if label == "ambulance":

            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            if cy < h//2 and cx > w//3 and cx < 2*w//3:
                return "Lane A"

            elif cy >= h//2 and cx > w//3 and cx < 2*w//3:
                return "Lane C"

            elif cx >= 2*w//3:
                return "Lane B"

            else:
                return "Lane D"

    return None