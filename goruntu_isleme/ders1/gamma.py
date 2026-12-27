import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("ornek_goruntu.jpg")
gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

gamma = 0.5
gamma_img = (255 * (gri / 255.0) ** gamma)

plt.ion()
plt.figure()
plt.subplot(2,1,1)
plt.title("Orijinal")
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), cmap="gray", vmax=255, vmin=0)
plt.axis("off")
plt.subplot(2,1,2)
plt.title("Gamma")
im = plt.imshow(gamma_img, cmap="gray", vmax=255, vmin=0)
plt.axis("off")
plt.show(block=False)
plt.pause(0.01)

while True:
    act = input("Action ([u]p [param] - [d]own [param] - [q]uit): ")
    act = act.split(" ")
    match act[0]:
        case "u":
            gamma = min(3.0, round(gamma + (float(act[1]) if len(act) == 2 else 0.1), 2))
        case "d":
            gamma = max(0.1, round(gamma - (float(act[1]) if len(act) == 2 else 0.1), 2))
        case "q":
            exit()
        case _:
            print("?")

    gamma_img = (255 * (gri / 255.0) ** gamma)
    print(gamma)
    im.set_data(gamma_img)
    plt.pause(0.01)