import cv2
import numpy as np
import matplotlib.pyplot as plt

goruntu = cv2.imread("ornek_goruntu.jpg")
if goruntu is None:
    raise FileNotFoundError("Görüntü bulunamadı. Dosya yolunu kontrol edin.")
gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)


def gamma_uygula(resim, gamma):
    return (255 * (resim / 255.0) ** gamma).astype(np.uint8)


def esikle(resim, T):
    _, sonuc = cv2.threshold(resim, T, 255, cv2.THRESH_BINARY)
    return sonuc


# Aynı iki işlem, farklı sıra
once_gamma = esikle(gamma_uygula(gri, 0.5), 127)
once_esik = gamma_uygula(esikle(gri, 127), 0.5)

print("Önce gamma, beyaz alan: %", round((once_gamma == 255).mean() * 100, 1))
print("Önce eşik,  beyaz alan: %", round((once_esik == 255).mean() * 100, 1))

sonuclar = [("Orijinal", gri), ("Gamma, sonra eşik", once_gamma), ("Eşik, sonra gamma", once_esik)]
plt.figure(figsize=(15, 4))
for i, (baslik, resim) in enumerate(sonuclar, start=1):
    plt.subplot(1, 3, i)
    plt.imshow(resim, cmap="gray", vmin=0, vmax=255)
    plt.title(baslik)
    plt.axis("off")
plt.tight_layout()
plt.show()
