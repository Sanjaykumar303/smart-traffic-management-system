# traffic_ui.py

import cv2
import numpy as np
import time


def show_signal_cycle(signal_cycle):

    signals = {
        "Lane A": (250,80),
        "Lane B": (420,250),
        "Lane C": (250,420),
        "Lane D": (80,250)
    }

    for lane, time_sec in signal_cycle:

        for t in range(time_sec, 0, -1):

            img = np.zeros((500,500,3), dtype=np.uint8)

            for l,(x,y) in signals.items():

                if l == lane:
                    color = (0,255,0)   # GREEN
                else:
                    color = (0,0,255)   # RED

                cv2.circle(img,(x,y),40,color,-1)

                cv2.putText(img,l,(x-40,y+70),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,(255,255,255),2)

            cv2.putText(img,
                        f"{lane} GREEN : {t}s",
                        (150,40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,(255,255,255),2)

            cv2.imshow("Smart Traffic Signal", img)

            cv2.waitKey(1000)

        time.sleep(1)

    cv2.destroyAllWindows()