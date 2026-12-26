# Görüntü İşleme, Ders 1: Temeller

DENEYAP Uzman programı, görüntü işleme modülünün ilk haftası. Bu klasörde derste kullandığımız bütün kodlar ve fotoğraflar var.

**Ders sunumu:** https://claude.ai/artifact/VmmM5ht1vuRuXDfpdh5pn7

## Kurulum

Python kurulu olmalı. Terminalde bu klasöre girip şunu yaz:

```
python -m pip install -r requirements.txt
```

## Çalıştırma

```
python 2_goruntu_okuma.py
```

Kodları bu klasörün içindeyken çalıştır. Fotoğraflar kodlarla aynı klasörde olmazsa "Görüntü bulunamadı" hatası alırsın.

## Kodlar

| Dosya | Ne yapıyor? | Kullandığı fotoğraf |
|---|---|---|
| `1_numpy_temelleri.py` | Matris oluşturma, eleman seçme, dilimleme | yok |
| `2_goruntu_okuma.py` | Fotoğrafı okuma, boyutuna bakma, gösterme | `cesme.jpg` |
| `3_kameradan_goruntu.py` | Canlı kamera. `s` kaydeder, `q` çıkar | kamera |
| `4_komsuluk_mesafe.py` | Piksel okuma, griye çevirme, komşular, üç mesafe | `cesme.jpg` |
| `5_yogunluk_donusumleri.py` | Parlaklık, negatif, gamma, kontrast germe, eşikleme | `ornek_goruntu.jpg` |
| `6_islem_hatti.py` | Aynı iki işlem, farklı sıra, farklı sonuç | `ornek_goruntu.jpg` |
| `7_kanallari_ayir.py` | Kırmızı, yeşil ve mavi kanalı ayrı gösterme | `cesme.jpg` |

## Kendin dene

- `5_yogunluk_donusumleri.py` içinde `gamma` için 0.3, 0.7, 2.0 ve `T` için 60, 90, 200 dene.
- `gorseller/cesme_soluk.jpg` ile kontrast germeyi dene. Gece fotoğrafında işe yaramayan yöntem burada neden işe yarıyor?
- `cesme.jpg` yerine kendi çektiğin bir fotoğrafı kullan. Dosya adında Türkçe karakter ve boşluk olmasın.
- Kamera kodunda `cv2.imshow` satırının üstüne `kare = 255 - kare` yaz ve canlı negatifi gör.

## Aklında kalsın

- Görüntü bir sayı tablosudur. Sayıyı değiştirirsen görüntü değişir.
- Piksele erişirken önce satır, sonra sütun: `goruntu[y, x]`. Saymak 0'dan başlar.
- OpenCV renkleri mavi, yeşil, kırmızı (BGR) sırasıyla okur. Matplotlib ile göstermeden önce RGB'ye çevir.
- Kütüphanenin adı kurarken `opencv-python`, kodda `cv2`.

## Görseller

Sunumdaki resimler `gorseller` klasöründe. `foy_` ile başlayanlar, `cesme.jpg`, `ornek_goruntu.jpg`, elma, sebze, hava ve gece fotoğrafları ders föylerinden alındı. Diğerlerinin kaynakları:

- `goz_damarlari.jpg`: Mikael Häggström, CC0, işlenmiş hali
- `otonom_arac.jpg`: Udacity CarND-LaneLines-P1, MIT, işlenmiş hali
- `guvenlik_kamerasi.jpg`: OpenCV örnek videosu, işlenmiş hali
- `uydu.jpg`: Rasterio örnek verisi
