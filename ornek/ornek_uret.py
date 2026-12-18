# Örnek (sentetik) saç görüntüsü üretir: ornek/ornek_sac.png
# Amaç: kendi fotoğrafı olmayan biri de notebook'u çalıştırabilsin.
# Bu gerçek bir saç fotoğrafı değildir; renkleri bilinen yapay bir görüntüdür.
# Çalıştırma (proje klasöründe):  python ornek/ornek_uret.py
import cv2
import numpy as np

rng = np.random.default_rng(0)   # sabit tohum: her çalıştırmada aynı görüntü
yukseklik = 600
genislik = 800

# 1) Arka plan: açık bej duvar (RGB)
goruntu = np.zeros((yukseklik, genislik, 3), dtype=np.float32)
goruntu[:, :] = (200, 190, 175)

# 2) Saç: üst kısım (kök) seviye 4, alt kısım (uçlar) seviye 7
sac_ust = 90      # satır, oranı 0.15
sac_alt = 510     # satır, oranı 0.85
sac_sol = 200     # sütun, oranı 0.25
sac_sag = 600     # sütun, oranı 0.75
gecis = 260       # kökün bitip uçların başladığı satır
goruntu[sac_ust:gecis, sac_sol:sac_sag] = (90, 60, 40)     # seviye 4 (kahve)
goruntu[gecis:sac_alt, sac_sol:sac_sag] = (175, 135, 85)   # seviye 7 (kumral)

# 3) Tel dokusu: her sütun biraz daha açık veya koyu
tel_parlakligi = rng.uniform(0.85, 1.15, size=sac_sag - sac_sol)
goruntu[sac_ust:sac_alt, sac_sol:sac_sag] *= tel_parlakligi[np.newaxis, :, np.newaxis]

# 4) Parlama (çok açık) ve gölge (çok koyu) çizgileri
for i in range(12):
    sutun = rng.integers(sac_sol, sac_sag)
    goruntu[sac_ust:sac_alt, sutun] = (245, 245, 245)
for i in range(12):
    sutun = rng.integers(sac_sol, sac_sag)
    goruntu[sac_ust:sac_alt, sutun] = (15, 12, 10)

# 5) Beyaz kağıt (A4) sağ üst köşede: oranı (0.80, 0.05, 0.95, 0.25)
goruntu[30:150, 640:760] = (245, 245, 245)

# 6) Kamera gürültüsü
goruntu += rng.normal(0, 4, size=goruntu.shape)

# 7) Sarımsı ışık: yeşil biraz, mavi daha çok azalır
goruntu[:, :, 1] *= 0.92
goruntu[:, :, 2] *= 0.75

goruntu = np.clip(goruntu, 0, 255).astype(np.uint8)
cv2.imwrite("ornek/ornek_sac.png", cv2.cvtColor(goruntu, cv2.COLOR_RGB2BGR))
print("ornek/ornek_sac.png kaydedildi.")
