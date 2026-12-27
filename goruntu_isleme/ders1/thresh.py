import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("ornek_goruntu.jpg")
gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

T = 127
non, thresh_img = cv2.threshold(gri, T, 255, cv2.THRESH_BINARY)

plt.ion()
plt.figure()
plt.subplot(2,1,1)
plt.title("Orijinal")
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), cmap="gray", vmax=255, vmin=0)
plt.axis("off")
plt.subplot(2,1,2)
plt.title("Thresh")
im = plt.imshow(thresh_img, cmap="gray", vmax=255, vmin=0)
plt.axis("off")
plt.show(block=False)
plt.pause(0.01)

while True:
    act = input("Action ([u]p [param] - [d]own [param] - [q]uit): ")
    act = act.split(" ")
    match act[0]:
        case "u":
            T = min(255, T + (int(act[1]) if len(act) == 2 else 10))
        case "d":
            T = max(0, T - (int(act[1]) if len(act) == 2 else 10))
        case "q":
            exit()
        case _:
            print("?")

    non, thresh_img = cv2.threshold(gri, T, 255, cv2.THRESH_BINARY)
    print(T)
    im.set_data(thresh_img)
    plt.pause(0.01)