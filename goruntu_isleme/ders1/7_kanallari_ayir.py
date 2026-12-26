import cv2
import matplotlib.pyplot as plt

goruntu = cv2.imread("cesme.jpg")
if goruntu is None:
    raise FileNotFoundError("Görüntü bulunamadı. Dosya yolunu kontrol edin.")

b, g, r = cv2.split(goruntu)        # OpenCV sırası: mavi, yeşil, kırmızı

plt.figure(figsize=(16, 5))
plt.subplot(1, 4, 1)
plt.imshow(cv2.cvtColor(goruntu, cv2.COLOR_BGR2RGB))
plt.title("Orijinal")
plt.axis("off")
for i, (baslik, kanal) in enumerate([("Kırmızı", r), ("Yeşil", g), ("Mavi", b)], start=2):
    plt.subplot(1, 4, i)
    plt.imshow(kanal, cmap="gray", vmin=0, vmax=255)   # açık yer: o renk çok
    plt.title(baslik + " kanal")
    plt.axis("off")
plt.tight_layout()
plt.show()
