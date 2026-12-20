# Satır Açıklama Kartı

Hocaya giden notebook'taki (`sac_rengi_olcer.ipynb`) **her kod satırı** ve tek cümlelik açıklaması. Satır numaraları notebook'un başından itibaren sayılır (boş satırlar sayılmaz). Sunum provası için: bir satır seç, kapat, açıklamasını sesli söyle.

## Hücre 1. Ayarlar (Saç Rengi Ölçer - sadece bu hücre değiştirilir)

| No | Kod | Açıklama |
|---|---|---|
| 1 | `import os` | Kütüphaneyi içe aktarır: klasör oluşturmak için (rapor kaydı). |
| 2 | `import glob` | Kütüphaneyi içe aktarır: klasördeki dosyaları listelemek için (toplu test). |
| 3 | `import textwrap` | Kütüphaneyi içe aktarır: uzun açıklama cümlelerini satırlara bölmek için (rapor). |
| 4 | `import cv2` | Kütüphaneyi içe aktarır: görüntü işleme. |
| 5 | `import numpy as np` | Kütüphaneyi içe aktarır: sayısal işlemler. |
| 6 | `import matplotlib.pyplot as plt` | Kütüphaneyi içe aktarır: ekranda gösterme. |
| 7 | `from matplotlib.patches import Rectangle` | Kütüphaneyi içe aktarır: rapordaki renk kareleri için. |
| 8 | `import mediapipe as mp` | Kütüphaneyi içe aktarır: google'ın hazır görüntü modelleri (saç bölütleme için). |
| 9 | `from mediapipe.tasks import python as mp_gorev` | MediaPipe'ın model ayarları (BaseOptions) bölümünü `mp_gorev` adıyla içe aktarır. |
| 10 | `from mediapipe.tasks.python import vision` | MediaPipe'ın görüntü modelleri (bölütleyici) bölümünü içe aktarır. |
| 11 | `FOTOGRAF = "ornek/ornek_sac.png"` | Analiz edilecek fotoğraf (selfie, portre veya saç fotoğrafı), ör. "fotograflar/selfie.jpg". |
| 12 | `A4_KUTUSU = None` | Fotoğrafta beyaz kağıt / beyaz duvar varsa yeri: (sol, üst, sağ, alt), 0-1 oran; yoksa None. |
| 13 | `SAC_KUTUSU = None` | Model saç bulamazsa elle verilecek saç bölgesi (aynı biçimde); None ise analiz durur. |
| 14 | `BOYA_RENGI = (180, 120, 60)` | Hedef boyanın RGB rengi (kırmızı, yeşil, mavi); BOYA_GORSELI verilirse kullanılmaz. |
| 15 | `BOYA_GORSELI = None` | Hedef renk için görsel: boya kutusu / renk kartelası / modelin fotoğrafı, ör. "fotograflar/boya.jpg". |
| 16 | `ONCEDEN_BOYALI = False` | Saç daha önce boyandıysa True (boya, eski boyayı açmaz). |
| 17 | `MODEL = "modeller/selfie_multiclass_256x256.tflite"` | Saç / yüz / giysi / arka planı ayıran hazır model. |
| 18 | `MIN_SAC_PIKSELI = 500` | Ölçülecek saç pikseli bundan azsa "saç bulunamadı". |
| 19 | `ORNEK_FOTOGRAF = "ornek/ornek_sac.png"` | Fotoğraf okunamazsa kullanılan örnek (sentetik, insan yok). |
| 20 | `ORNEK_SAC_KUTUSU = (0.30, 0.25, 0.70, 0.75)` | Örnek görüntüdeki saçın yeri. |
| 21 | `ORNEK_A4_KUTUSU = (0.80, 0.05, 0.95, 0.25)` | Örnek görüntüdeki beyaz kağıdın yeri. |

## Hücre 2. Fotoğrafı yükle

| No | Kod | Açıklama |
|---|---|---|
| 22 | `def kutu_gecerli_mi(kutu):` | Bir oran kutusunun geçerli olup olmadığını kontrol eden fonksiyonu tanımlar. |
| 23 | `    sol, ust, sag, alt = kutu` | Kutudaki 4 oranı (sol, üst, sağ, alt) ayrı değişkenlere açar. |
| 24 | `    return 0 <= sol < sag <= 1 and 0 <= ust < alt <= 1` | Oranlar 0-1 arasında, sol < sağ, üst < alt. |
| 25 | `goruntu_bgr = cv2.imread(FOTOGRAF)` | OpenCV fotoğrafı BGR sırasıyla okur; okuyamazsa None döner. |
| 26 | `if goruntu_bgr is None:` | Fotoğraf okunamadıysa (dosya yok veya bozuk) aşağıdaki satırlar çalışır. |
| 27 | `    print(f"UYARI: '{FOTOGRAF}' okunamadı (dosya yok, bozuk veya desteklenmeyen biçim). Örnek görüntü kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 28 | `    FOTOGRAF = ORNEK_FOTOGRAF` | Fotoğraf yolunu örnek görüntüyle değiştirir. |
| 29 | `    goruntu_bgr = cv2.imread(FOTOGRAF)` | Fotoğrafı (veya örnek görüntüyü) BGR sırasıyla okur. |
| 30 | `if FOTOGRAF == ORNEK_FOTOGRAF:` | Örnek görüntüde insan yok: saç ve kağıt için hazır kutuları kullan. |
| 31 | `    SAC_KUTUSU = ORNEK_SAC_KUTUSU` | Örnek görüntüdeki saçın hazır kutusunu kullanır. |
| 32 | `    A4_KUTUSU = ORNEK_A4_KUTUSU` | Örnek görüntüdeki beyaz kağıdın hazır kutusunu kullanır. |
| 33 | `goruntu = cv2.cvtColor(goruntu_bgr, cv2.COLOR_BGR2RGB)` | Ekranda doğru renk için RGB'ye çevir. |
| 34 | `yukseklik, genislik = goruntu.shape[:2]` | Görüntünün piksel cinsinden yüksekliğini ve genişliğini alır. |
| 35 | `print(f"Fotoğraf: {FOTOGRAF}  ({genislik} x {yukseklik} piksel)")` | Ekrana bilgi / sonuç yazar. |
| 36 | `gri_mi = np.array_equal(goruntu[:, :, 0], goruntu[:, :, 1]) and np.array_equal(goruntu[:, :, 1], goruntu[:, :, 2])` | Üç renk kanalı birebir aynı mı diye bakar; aynıysa fotoğraf siyah-beyazdır. |
| 37 | `if gri_mi:` | Üç kanal aynıysa fotoğraf siyah-beyazdır. |
| 38 | `    print("UYARI: Fotoğraf siyah-beyaz; saçın tonu ölçülemez, seviye yalnızca açıklığa göre yaklaşık bulunur.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 39 | `if A4_KUTUSU is not None and not kutu_gecerli_mi(A4_KUTUSU):` | Bir A4 kutusu verilmiş ama geçersizse aşağıdaki satırlar çalışır. |
| 40 | `    print("UYARI: A4_KUTUSU geçersiz (0-1 arası olmalı, sol < sağ, üst < alt). Işık düzeltmesi yapılmayacak.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 41 | `    A4_KUTUSU = None` | Kağıdı yok sayar; ışık düzeltmesi yapılmaz. |

## Hücre 3. Saç maskesi: fotoğrafta YALNIZCA saç piksellerini bul (kaş, göz, ten, sakal, giysi, arka plan hariç)

| No | Kod | Açıklama |
|---|---|---|
| 42 | `model_verisi = open(MODEL, "rb").read()` | Modeli bayt olarak oku (Türkçe karakterli yollarda da çalışır). |
| 43 | `temel_ayar = mp_gorev.BaseOptions(model_asset_buffer=model_verisi)` | Modelin temel ayarını oluşturur: model dosyanın baytlarından yüklenecek. |
| 44 | `secenekler = vision.ImageSegmenterOptions(base_options=temel_ayar, output_category_mask=True)` | Bölütleyici seçeneklerini ayarlar: her piksel için sınıf numarası (kategori maskesi) istenir. |
| 45 | `bolutleyici = vision.ImageSegmenter.create_from_options(secenekler)` | Model bir kez yüklenir, her fotoğrafta kullanılır. |
| 46 | `def sac_maskesi_bul(resim):` | Bir fotoğraftaki saç maskesini bulan fonksiyonu tanımlar. |
| 47 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 48 | `    sonuc = bolutleyici.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(resim)))` | Görüntüyü MediaPipe biçimine çevirip modele verir; model her pikseli sınıflandırır. |
| 49 | `    siniflar = np.squeeze(sonuc.category_mask.numpy_view())` | Her piksel: 0 arka plan, 1 saç, 2 vücut derisi, 3 yüz derisi, 4 giysi, 5 diğer. |
| 50 | `    sac = (siniflar == 1).astype(np.uint8)` | Yalnızca "saç" sınıfı (1 = saç, 0 = değil). |
| 51 | `    cekirdek = max(3, min(boy, en) // 100)` | Temizleme boyutu fotoğrafın boyutuna göre (kısa kenarın %1'i). |
| 52 | `    sac = cv2.morphologyEx(sac, cv2.MORPH_OPEN, np.ones((cekirdek, cekirdek), np.uint8))` | Açma: küçük gürültü noktalarını sil. |
| 53 | `    _, yuz_etiketleri, yuz_bilgi, _ = cv2.connectedComponentsWithStats((siniflar == 3).astype(np.uint8))` | Yüz derisi parçaları. |
| 54 | `    yuz_alanlari = yuz_bilgi[1:, cv2.CC_STAT_AREA]` | 0. parça arka plan; geri kalanlar yüz parçaları. |
| 55 | `    kisi_sayisi = int(np.sum((yuz_alanlari > 0.1 * yuz_alanlari.max(initial=0)) & (yuz_alanlari > 0.002 * siniflar.size)))` | En büyük yüzün %10'undan ve fotoğrafın %0.2'sinden büyük parçalar = kişi. |
| 56 | `    if kisi_sayisi > 1:` | Fotoğrafta birden fazla kişi varsa aşağıdaki satırlar çalışır. |
| 57 | `        ana_yuz = np.argmax(yuz_alanlari) + 1` | En büyük yüz = ana kişi. |
| 58 | `        ana_yuz_cevresi = (yuz_etiketleri == ana_yuz).astype(np.uint8)` | Yalnızca ana yüzün piksellerinden oluşan bir maske yapar (1 = ana yüz). |
| 59 | `        ana_yuz_cevresi = cv2.dilate(ana_yuz_cevresi, np.ones((10 * cekirdek, 10 * cekirdek), np.uint8))` | Yüzü biraz büyüt (saç çizgisine değsin). |
| 60 | `        _, sac_etiketleri = cv2.connectedComponents(sac)` | Saç maskesini birbirinden ayrı parçalara böl. |
| 61 | `        degen_parcalar = np.unique(sac_etiketleri[(ana_yuz_cevresi > 0) & (sac > 0)])` | Ana yüze değen saç parçaları. |
| 62 | `        sac = np.isin(sac_etiketleri, degen_parcalar[degen_parcalar > 0]).astype(np.uint8)` | Yalnızca onları tut. |
| 63 | `    olcum = cv2.erode(sac, np.ones((3 * cekirdek, 3 * cekirdek), np.uint8)) > 0` | Aşındırma: arka planla karışan tel uçları ölçülmesin. |
| 64 | `    return olcum, sac > 0, siniflar, kisi_sayisi` | Ölçüm maskesini, saç maskesini, piksel sınıflarını ve kişi sayısını döndürür. |
| 65 | `olcum_maskesi, sac_maskesi, siniflar, kisi_sayisi = sac_maskesi_bul(goruntu)` | Fonksiyonu yüklenen fotoğrafa uygular ve dört sonucu değişkenlere alır. |
| 66 | `if kisi_sayisi > 1:` | Fotoğrafta birden fazla kişi varsa aşağıdaki satırlar çalışır. |
| 67 | `    print(f"UYARI: Fotoğrafta {kisi_sayisi} kişi var; yalnızca en büyük yüzün (ana kişinin) saçı ölçülecek.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 68 | `model_buldu = olcum_maskesi.sum() >= MIN_SAC_PIKSELI` | Model yeterli saç buldu mu?. |
| 69 | `analiz_var = True` | Analiz yapılabilecek mi?. |
| 70 | `if model_buldu:` | Model yeterli saç bulduysa aşağıdaki satırlar çalışır. |
| 71 | `    print(f"Saç bulundu: fotoğrafın %{100 * olcum_maskesi.mean():.1f}'i ölçülecek.")` | Ekrana bilgi / sonuç yazar. |
| 72 | `    if olcum_maskesi.mean() < 0.005:` | Saç fotoğrafın %0.5'inden azsa. |
| 73 | `        print("UYARI: Görünen saç çok az; sonuç güvenilir olmayabilir. Saçın daha çok göründüğü bir fotoğraf dene.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 74 | `elif SAC_KUTUSU is not None and kutu_gecerli_mi(SAC_KUTUSU):` | Saç bulunamadı ama elle geçerli bir saç kutusu verildiyse aşağıdaki satırlar çalışır. |
| 75 | `    print("UYARI: Model yeterli saç bulamadı; elle verilen SAC_KUTUSU kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 76 | `    sol, ust, sag, alt = SAC_KUTUSU` | Saç kutusunun 4 oranını ayrı değişkenlere açar. |
| 77 | `    olcum_maskesi = np.zeros(siniflar.shape, dtype=bool)` | Fotoğrafla aynı boyutta, tamamen 'yanlış' (False) bir maske oluşturur. |
| 78 | `    olcum_maskesi[int(ust * yukseklik):int(alt * yukseklik), int(sol * genislik):int(sag * genislik)] = True` | Oranları piksele çevirip kutunun içini 'doğru' (True) yapar; ölçüm bu kutudan yapılacak. |
| 79 | `    sac_maskesi = olcum_maskesi.copy()` | Önizleme için saç maskesini de aynı kutu yapar. |
| 80 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 81 | `    print("SONUÇ: Fotoğrafta saç bulunamadı (saç görünmüyor, şapka/bone, kel veya insan yok). Analiz yapılamadı.")` | Saç bulunamadığını kullanıcıya yazar. |
| 82 | `    print("İstersen 1. hücrede SAC_KUTUSU ile saç bölgesini elle verebilirsin.")` | Ekrana bilgi / sonuç yazar. |
| 83 | `    analiz_var = False` | Analizin yapılamayacağını işaretler; sonraki hücreler ölçüm yapmadan atlanır. |
| 84 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 85 | `    parlak_oran = np.mean(goruntu[olcum_maskesi].max(axis=1) >= 250)` | Saç piksellerinden kaçı "patlamış" (beyaza doymuş)?. |
| 86 | `    if parlak_oran > 0.10:` | Saç piksellerinin %10'undan fazlası patlamışsa aşağıdaki uyarı verilir. |
| 87 | `        print(f"UYARI: Saçın %{100 * parlak_oran:.0f}'i aşırı parlak (flaş veya güçlü ışık); sonuç olduğundan açık çıkabilir.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 88 | `    for sinif_no, sinif_adi in [(3, "yüz derisi (kaş, göz, sakal dahil)"), (4, "giysi"), (0, "arka plan")]:` | Yüz derisi, giysi ve arka plan sınıfları için sırayla kontrol yapar. |
| 89 | `        karisan = np.sum(olcum_maskesi & (siniflar == sinif_no))` | Hem ölçülecek hem bu sınıfta olan piksel sayısı. |
| 90 | `        print(f"Ölçüme giren {sinif_adi} pikseli: {karisan}")` | Ekrana bilgi / sonuç yazar. |
| 91 | `renkli = goruntu.copy()` | Kanıt görselini boyamak için fotoğrafın bir kopyasını alır. |
| 92 | `renkli[siniflar == 3] = (255, 140, 0)` | Yüz derisi turuncu. |
| 93 | `renkli[siniflar == 4] = (0, 80, 255)` | Giysi mavi. |
| 94 | `renkli[olcum_maskesi] = (0, 220, 0)` | Ölçülecek saç yeşil. |
| 95 | `kanit = cv2.addWeighted(goruntu, 0.5, renkli, 0.5, 0)` | Iki görüntüyü yarı yarıya karıştır. |
| 96 | `plt.figure(figsize=(12, 6))` | Geniş çizim alanı. |
| 97 | `plt.imshow(np.hstack([goruntu, kanit]))` | Fotoğrafı ve kanıt görselini yan yana birleştirip çizer. |
| 98 | `plt.title("Solda: fotoğraf \| Sağda: yeşil = ölçülen saç, turuncu = yüz, mavi = giysi")` | Çizimin başlığını yazar. |
| 99 | `plt.axis("off")` | Eksen çizgilerini ve sayılarını gizler. |
| 100 | `plt.show()` | Çizimi ekranda gösterir. |

## Hücre 4. Işık düzeltmesi (beyaz dengesi)

| No | Kod | Açıklama |
|---|---|---|
| 101 | `def isik_duzelt(resim, a4_kutusu):` | Beyaz referansa göre ışığı düzelten fonksiyonu tanımlar. |
| 102 | `    resim = resim.astype(np.float32)` | Çarpma için ondalıklı sayıya çevir. |
| 103 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 104 | `    k_sol, k_ust, k_sag, k_alt = a4_kutusu` | Kağıt kutusunun 4 oranını ayrı değişkenlere açar. |
| 105 | `    kagit = resim[int(k_ust * boy):int(k_alt * boy), int(k_sol * en):int(k_sag * en)]` | Oranları piksele çevirip kağıt bölgesini keser. |
| 106 | `    referans = kagit.mean(axis=(0, 1))` | Kağıdın R, G, B ortalaması. |
| 107 | `    referans = np.maximum(referans, 1)` | Sıfıra bölmeyi önle (tamamen siyah görüntü). |
| 108 | `    kazanc = 255 / referans` | Kağıt bembeyaz (255) olsun diye her kanal için çarpan. |
| 109 | `    duzeltilmis = resim * kazanc` | Her pikselin R, G, B değerini kendi kanalının çarpanıyla çarpar. |
| 110 | `    return np.clip(duzeltilmis, 0, 255).astype(np.uint8)` | 0-255 dışına taşanı kırp. |
| 111 | `goruntu_duzeltilmis = goruntu` | Kağıt yoksa görüntü olduğu gibi kalır. |
| 112 | `isik_duzeltildi = A4_KUTUSU is not None` | Rapor için: düzeltme yapıldı mı?. |
| 113 | `if isik_duzeltildi:` | Beyaz referans varsa ışık düzeltmesi yapılır. |
| 114 | `    goruntu_duzeltilmis = isik_duzelt(goruntu, A4_KUTUSU)` | Fotoğrafa ışık düzeltmesini uygular. |
| 115 | `    print("Beyaz referansa göre ışık düzeltmesi yapıldı.")` | Ekrana bilgi / sonuç yazar. |
| 116 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 117 | `    print("Not: Beyaz referans (A4_KUTUSU) yok; ışık düzeltmesi yapılmadı, sonuç ortam ışığına göre ±1-2 seviye kayabilir.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 5. Saç rengini ölç (Lab, medyan), seviyesini ve tonunu bul

| No | Kod | Açıklama |
|---|---|---|
| 118 | `SEVIYE_RGB = np.array([(12, 10, 10), (35, 25, 20), (60, 40, 28), (90, 60, 40), (120, 85, 55),` | 10 seviyenin referans RGB renklerini tanımlar (1-5. seviyeler bu satırda). |
| 119 | `                       (150, 110, 70), (175, 135, 85), (200, 160, 105), (220, 185, 125), (240, 215, 160)])` | Referans renklerin devamı (6-10. seviyeler). |
| 120 | `def lab_cevir(pikseller):` | RGB pikselleri Lab'a çeviren fonksiyonu tanımlar. |
| 121 | `    renkler = pikseller.reshape(-1, 1, 3).astype(np.float32) / 255` | 0-1 ondalık verirsek OpenCV gerçek Lab verir (L: 0-100). |
| 122 | `    lab = cv2.cvtColor(renkler, cv2.COLOR_RGB2LAB)` | OpenCV ile RGB'den Lab renk uzayına çevirir. |
| 123 | `    return lab.reshape(-1, 3)` | Sonucu düz bir 'piksel sayısı × 3' listesi olarak döndürür. |
| 124 | `SEVIYE_LAB = lab_cevir(SEVIYE_RGB)` | Tablodaki 10 rengin Lab karşılığı. |
| 125 | `def rengi_olc(pikseller):` | Piksellerin tipik rengini ve seviyesini bulan fonksiyonu tanımlar. |
| 126 | `    lab = lab_cevir(pikseller)` | Pikselleri Lab'a çevirir. |
| 127 | `    lab_medyan = np.median(lab, axis=0)` | Tipik renk: medyan, parlama ve gölgeden az etkilenir. |
| 128 | `    uzakliklar = np.linalg.norm(SEVIYE_LAB - lab_medyan, axis=1)` | Her seviyeye Lab uzaklığı. |
| 129 | `    seviye = np.argmin(uzakliklar) + 1` | En yakın seviye (sıra 0'dan başlar, +1). |
| 130 | `    return lab_medyan, seviye` | Tipik rengi (Lab) ve seviyeyi döndürür. |
| 131 | `def tonu_bul(lab, seviye):` | Bir rengin tonunu (siyah, doğal, küllü, altın, kızıl, gri, fantezi) bulan fonksiyonu tanımlar. |
| 132 | `    L, a, b = lab` | L açıklık, a yeşil-kırmızı, b mavi-sarı. |
| 133 | `    doygunluk = np.hypot(a, b)` | Rengin canlılığı (C): 0 = gri, büyüdükçe canlı. |
| 134 | `    renk_acisi = np.degrees(np.arctan2(b, a))` | Rengin yönü (h): ~45 kızıl, ~75 kahve/sarı, eksi = mavi/pembe. |
| 135 | `    referans_doygunluk = np.hypot(SEVIYE_LAB[seviye - 1, 1], SEVIYE_LAB[seviye - 1, 2])` | Aynı seviyedeki doğal saçın canlılığı. |
| 136 | `    if L < 20 and doygunluk < 12:` | Renk çok koyu ve neredeyse renksizse aşağıdaki satır çalışır. |
| 137 | `        return "siyah / çok koyu (ton ayırt edilemez)"` | Tonu "siyah / çok koyu (ton ayırt edilemez)" olarak döndürür. |
| 138 | `    if doygunluk < 8 and L >= 45:` | Renk renksiz ama açıksa aşağıdaki satır çalışır. |
| 139 | `        return "gri / beyaz (pigmentsiz)"` | Tonu "gri / beyaz (pigmentsiz)" olarak döndürür. |
| 140 | `    if doygunluk >= 20 and not (15 <= renk_acisi <= 100):` | Doğal saç renk açısı dışında, canlı bir renk. |
| 141 | `        if -45 <= renk_acisi < 15:` | Renk açısı pembe-mor aralığındaysa aşağıdaki satır çalışır. |
| 142 | `            return "fantezi: pembe / mor"` | Tonu "fantezi: pembe / mor" olarak döndürür. |
| 143 | `        if -135 <= renk_acisi < -45:` | Renk açısı mavi-mor aralığındaysa aşağıdaki satır çalışır. |
| 144 | `            return "fantezi: mavi / mor"` | Tonu "fantezi: mavi / mor" olarak döndürür. |
| 145 | `        return "fantezi: yeşil / turkuaz"` | Tonu "fantezi: yeşil / turkuaz" olarak döndürür. |
| 146 | `    if a >= 20 and renk_acisi <= 60:` | Kırmızı payı yüksek. |
| 147 | `        return "kızıl / bakır"` | Tonu "kızıl / bakır" olarak döndürür. |
| 148 | `    if doygunluk < 0.6 * referans_doygunluk:` | Aynı seviyedeki doğal saçtan belirgin soluk. |
| 149 | `        return "küllü / soğuk"` | Tonu "küllü / soğuk" olarak döndürür. |
| 150 | `    if doygunluk > 1.3 * referans_doygunluk:` | Aynı seviyedeki doğal saçtan belirgin canlı. |
| 151 | `        return "altın / sıcak"` | Tonu "altın / sıcak" olarak döndürür. |
| 152 | `    return "doğal"` | Tonu "doğal" olarak döndürür. |
| 153 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 154 | `    sac_pikselleri = goruntu_duzeltilmis[olcum_maskesi]` | Yalnızca saç maskesindeki pikseller. |
| 155 | `    sac_lab, sac_seviye = rengi_olc(sac_pikselleri)` | Saçın tipik rengini (Lab) ve seviyesini ölçer. |
| 156 | `    sac_tonu = tonu_bul(sac_lab, sac_seviye)` | Saçın tonunu bulur. |
| 157 | `    if isik_duzeltildi:` | Beyaz referans varsa ışık düzeltmesi yapılır. |
| 158 | `        seviye_araligi = f"{sac_seviye}"` | Işık düzeltildiyse seviye tek sayı olarak yazılır. |
| 159 | `    else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 160 | `        seviye_araligi = f"{sac_seviye} (beyaz referans yok: muhtemelen {max(1, sac_seviye - 1)}-{min(10, sac_seviye + 1)})"` | Işık belirsizliği ±1. |
| 161 | `    print(f"Saç seviyesi: {seviye_araligi}  (1 = siyah, 10 = açık sarı)")` | Ekrana bilgi / sonuç yazar. |
| 162 | `    print(f"Saç tonu: {sac_tonu}   (Lab: L = {sac_lab[0]:.1f}, a = {sac_lab[1]:.1f}, b = {sac_lab[2]:.1f})")` | Ekrana bilgi / sonuç yazar. |
| 163 | `    if sac_tonu.startswith("gri") or sac_tonu.startswith("fantezi"):` | Saç gri/beyaz veya fantezi renkse aşağıdaki not yazılır. |
| 164 | `        print("Not: Gri/beyaz ve fantezi renklerde 1-10 seviye ölçeği yalnızca yaklaşık açıklığı gösterir.")` | Ekrana bilgi / sonuç yazar. |
| 165 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 166 | `    print("Saç bulunamadığı için renk ölçülmedi.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 6. Hedef boya ile karşılaştırma ve olası sonuç

| No | Kod | Açıklama |
|---|---|---|
| 167 | `def boya_rengini_bul(yol):` | Hedef renk görselinden renk piksellerini çıkaran fonksiyonu tanımlar. |
| 168 | `    resim_bgr = cv2.imread(yol)` | Hedef renk görselini okur. |
| 169 | `    if resim_bgr is None:` | Görsel okunamadıysa aşağıdaki satır çalışır. |
| 170 | `        return None, "okunamadı"` | Görsel okunamadığı için piksel yerine None ve 'okunamadı' bilgisini döndürür. |
| 171 | `    resim = cv2.cvtColor(resim_bgr, cv2.COLOR_BGR2RGB)` | Görseli BGR'den RGB'ye çevirir. |
| 172 | `    olcum, _, siniflar_b, _ = sac_maskesi_bul(resim)` | Kutudaki modelin saçını aynı yöntemle bul. |
| 173 | `    if olcum.sum() >= MIN_SAC_PIKSELI:` | Görselde yeterli saç bulunduysa aşağıdaki satır çalışır. |
| 174 | `        return resim[olcum], "görseldeki modelin saçından"` | Görseldeki modelin saç piksellerini ve kaynağını döndürür. |
| 175 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 176 | `    orta = resim[boy // 4:3 * boy // 4, en // 4:3 * en // 4]` | Görselin ortadaki yarısı. |
| 177 | `    orta_sinif = siniflar_b[boy // 4:3 * boy // 4, en // 4:3 * en // 4]` | Görselin ortadaki yarısının piksel sınıflarını da keser. |
| 178 | `    orta = orta[(orta_sinif != 2) & (orta_sinif != 3) & (orta_sinif != 4)]` | Ten, yüz ve giysi pikselleri ölçülmesin. |
| 179 | `    renkli = orta[orta.min(axis=1) < 235]` | Beyaz zemini (her kanalı çok açık pikselleri) at. |
| 180 | `    if len(renkli) == 0:` | Beyaz atıldıktan sonra hiç piksel kalmadıysa aşağıdaki satır çalışır. |
| 181 | `        renkli = orta` | Bu durumda ortadaki bütün pikselleri kullanır. |
| 182 | `    return renkli, "görselin ortasındaki renkten"` | Ortadaki renkli pikselleri ve kaynağını döndürür. |
| 183 | `ALT_PIGMENT = {1: "kırmızı", 2: "kırmızı", 3: "kırmızı-turuncu", 4: "kızıl-turuncu", 5: "turuncu",` | Her seviyede saç açılırken ortaya çıkan doğal alt tonların sözlüğü (1-5. seviyeler). |
| 184 | `               6: "turuncu", 7: "turuncu-sarı", 8: "sarı-turuncu", 9: "sarı", 10: "açık sarı"}` | Saç açılırken ortaya çıkan doğal alt ton. |
| 185 | `def boyama_yorumu(sac_seviye, sac_tonu, hedef_seviye, hedef_tonu, onceden_boyali):` | Olası boyama sonucunu kurallarla açıklayan fonksiyonu tanımlar. |
| 186 | `    fark = hedef_seviye - sac_seviye` | Artı: açmak gerekiyor, eksi: koyulaştırma. |
| 187 | `    cumleler = []` | Açıklama cümlelerini toplamak için boş bir liste açar. |
| 188 | `    beklenen = hedef_seviye` | Başlangıçta beklenen seviyeyi hedef seviye kabul eder. |
| 189 | `    if hedef_tonu.startswith("fantezi") and sac_seviye < 8:` | Hedef fantezi renk ve saç 8. seviyeden koyuysa aşağıdaki satırlar çalışır. |
| 190 | `        beklenen = sac_seviye` | Saç açılamayacağı için beklenen seviye saçın kendi seviyesi olur. |
| 191 | `        cumleler.append("Fantezi renkler (pembe, mavi, yeşil...) koyu saçta görünmez; önce saçı yaklaşık 8-10. seviyeye açmak gerekir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 192 | `    elif fark <= 0:` | Hedef saçtan koyu veya aynıysa (koyulaştırma) aşağıdaki satırlar çalışır. |
| 193 | `        cumleler.append("Hedef renk saçından koyu veya aynı seviyede: koyulaştırma boyayla genellikle tek seferde olur.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 194 | `        if fark <= -3:` | 3 seviye veya daha fazla koyulaşma varsa ek uyarı eklenir. |
| 195 | `            cumleler.append("Çok fazla koyulaşma var: renk beklenenden koyu ve düz görünebilir; bir ara ton denemek daha güvenlidir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 196 | `    elif onceden_boyali:` | Açmak gerekiyor ve saç önceden boyalıysa aşağıdaki satırlar çalışır. |
| 197 | `        beklenen = sac_seviye` | Saç açılamayacağı için beklenen seviye saçın kendi seviyesi olur. |
| 198 | `        cumleler.append("Saç daha önce boyanmış: boya, eski boyayı açmaz. Önce renk açıcı / boya sökücü gerekir; yoksa saç yaklaşık bu seviyede kalır, yalnızca tonu değişir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 199 | `    elif fark <= 2:` | 1-2 seviye açmak gerekiyorsa aşağıdaki satır çalışır. |
| 200 | `        cumleler.append(f"Kalıcı boyalar genellikle 1-2 seviye açabilir: hedefe ({hedef_seviye}. seviye) yakın sonuç beklenir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 201 | `    elif fark <= 4:` | 3-4 seviye açmak gerekiyorsa aşağıdaki satırlar çalışır. |
| 202 | `        beklenen = sac_seviye + 3` | Yüksek açıcı boyayla en fazla yaklaşık 3 seviye açılabileceği varsayılır. |
| 203 | `        cumleler.append(f"{fark} seviye açmak gerekiyor: yüksek açıcı (high-lift) boya gerekir; tek seferde yaklaşık {beklenen}. seviyeye çıkılabilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 204 | `    else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 205 | `        beklenen = sac_seviye + 3` | Yüksek açıcı boyayla en fazla yaklaşık 3 seviye açılabileceği varsayılır. |
| 206 | `        cumleler.append(f"{fark} seviye açmak gerekiyor: boya tek başına bu farkı kapatamaz (yaklaşık en fazla 3 seviye açar). Önce saç açıcı (dekolorasyon) gerekir, birden fazla seans olabilir; profesyonel destek önerilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 207 | `    if beklenen > sac_seviye:` | Saç açılacaksa ortaya çıkacak alt ton açıklaması eklenir. |
| 208 | `        cumleler.append(f"Saç {beklenen}. seviyeye açılırken {ALT_PIGMENT[beklenen]} bir alt ton ortaya çıkar; hedef ton küllü/soğuksa bu sıcaklık görünebilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 209 | `    if sac_tonu.startswith("gri"):` | Saç gri/beyazsa ek öneri eklenir. |
| 210 | `        cumleler.append("Gri/beyaz saçta boyanın tutması için 'beyaz kapatma' özellikli boya önerilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 211 | `    cumleler.append("Bu bir tahmindir: gerçek sonuç boyanın markasına, oksidan oranına, bekleme süresine ve saçın yapısına bağlıdır.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 212 | `    return beklenen, cumleler` | Beklenen seviyeyi ve açıklama cümlelerini döndürür. |
| 213 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 214 | `    hedef_pikseller = np.array([BOYA_RENGI])` | Varsayılan: ayardaki RGB rengi. |
| 215 | `    hedef_kaynagi = "BOYA_RENGI ayarından"` | Hedef rengin nereden geldiğini (raporda göstermek için) yazar. |
| 216 | `    if BOYA_GORSELI is not None:` | Bir hedef renk görseli verildiyse aşağıdaki satırlar çalışır. |
| 217 | `        pikseller, nereden = boya_rengini_bul(BOYA_GORSELI)` | Görselden hedef renk piksellerini ve nereden alındığını bulur. |
| 218 | `        if pikseller is None:` | Görsel okunamadıysa aşağıdaki uyarı verilir. |
| 219 | `            print(f"UYARI: '{BOYA_GORSELI}' okunamadı; BOYA_RENGI kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 220 | `        else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 221 | `            hedef_pikseller = pikseller` | Hedef renk olarak görselden çıkan pikselleri kullanır. |
| 222 | `            hedef_kaynagi = f"'{BOYA_GORSELI}' görselinden, {nereden}"` | Hedef rengin kaynağını görsel adıyla birlikte yazar. |
| 223 | `    hedef_lab, hedef_seviye = rengi_olc(hedef_pikseller)` | Hedef rengin Lab değerini ve seviyesini ölçer. |
| 224 | `    hedef_tonu = tonu_bul(hedef_lab, hedef_seviye)` | Hedef rengin tonunu bulur. |
| 225 | `    seviye_farki = hedef_seviye - sac_seviye` | Artı ise hedef daha açık. |
| 226 | `    delta_e = np.linalg.norm(hedef_lab - sac_lab)` | ΔE: Lab'da iki renk arası uzaklık. |
| 227 | `    print(f"Hedef renk ({hedef_kaynagi}): seviye {hedef_seviye}, ton: {hedef_tonu}")` | Ekrana bilgi / sonuç yazar. |
| 228 | `    print(f"Saç: seviye {sac_seviye}, ton: {sac_tonu}")` | Ekrana bilgi / sonuç yazar. |
| 229 | `    print(f"Fark: {seviye_farki:+d} seviye, ΔE = {delta_e:.1f}")` | Ekrana bilgi / sonuç yazar. |
| 230 | `    if seviye_farki > 0:` | Hedef saçtan açıksa aşağıdaki satır çalışır. |
| 231 | `        print(f"Hedef renk, saçından {seviye_farki} seviye daha açık.")` | Ekrana bilgi / sonuç yazar. |
| 232 | `    elif seviye_farki < 0:` | Hedef saçtan koyuysa aşağıdaki satır çalışır. |
| 233 | `        print(f"Hedef renk, saçından {-seviye_farki} seviye daha koyu.")` | Ekrana bilgi / sonuç yazar. |
| 234 | `    else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 235 | `        print("Hedef renk ile saç aynı seviyede.")` | Ekrana bilgi / sonuç yazar. |
| 236 | `    beklenen_seviye, cumleler = boyama_yorumu(sac_seviye, sac_tonu, hedef_seviye, hedef_tonu, ONCEDEN_BOYALI)` | Olası sonucu kurallarla hesaplar: beklenen seviye ve açıklamalar. |
| 237 | `    print(f"\nOlası sonuç: yaklaşık {beklenen_seviye}. seviye")` | Ekrana bilgi / sonuç yazar. |
| 238 | `    for cumle in cumleler:` | Açıklama cümlelerini sırayla dolaşır. |
| 239 | `        print(" -", cumle)` | Ekrana bilgi / sonuç yazar. |
| 240 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 241 | `    print("Saç bulunamadığı için boya karşılaştırması yapılmadı.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 7. Renk önizlemesi: YALNIZCA saçın rengi değişir (yüz, kaş, göz, ten, giysi aynı kalır; saçın dokusu korunur)

| No | Kod | Açıklama |
|---|---|---|
| 242 | `def saci_boya(resim, maske, siniflar, kaynak_lab, hedef_lab):` | Yalnızca saçın rengini değiştiren önizleme fonksiyonunu tanımlar. |
| 243 | `    lab = cv2.cvtColor(resim.astype(np.float32) / 255, cv2.COLOR_RGB2LAB)` | Tüm görüntüyü Lab'a çevir. |
| 244 | `    olcek = np.clip((hedef_lab[0] + 10) / (kaynak_lab[0] + 10), 0.5, 3.0)` | Açık renkte parlak-koyu farkları da büyür. |
| 245 | `    yeni = lab.copy()` | Yeni renkleri yazmak için Lab görüntünün bir kopyasını alır. |
| 246 | `    yeni[:, :, 0] = hedef_lab[0] + (lab[:, :, 0] - kaynak_lab[0]) * olcek` | Açıklık: hedef + her pikselin kendi farkı (doku, parlama korunur). |
| 247 | `    yeni[:, :, 1] = hedef_lab[1] + (lab[:, :, 1] - kaynak_lab[1])` | A: hedefin tonu + pikselin kendi farkı. |
| 248 | `    yeni[:, :, 2] = hedef_lab[2] + (lab[:, :, 2] - kaynak_lab[2])` | B: aynı şekilde. |
| 249 | `    yeni[:, :, 0] = np.clip(yeni[:, :, 0], 0, 100)` | Açıklık değerini Lab'ın geçerli aralığına (0-100) sıkıştırır. |
| 250 | `    yeni_rgb = np.clip(cv2.cvtColor(yeni, cv2.COLOR_LAB2RGB), 0, 1)` | Yeni Lab görüntüyü RGB'ye çevirir ve 0-1 aralığına sıkıştırır. |
| 251 | `    yumusatma = max(1.0, min(resim.shape[:2]) / 500)` | Kenar yumuşatma miktarı fotoğraf boyutuna göre. |
| 252 | `    agirlik = cv2.GaussianBlur(maske.astype(np.float32), (0, 0), yumusatma)` | Saç kenarları yumuşak geçsin. |
| 253 | `    agirlik[(siniflar >= 2)] = 0` | Vücut derisi, yüz (kaş, göz dahil), giysi, aksesuar: kesinlikle değişmez. |
| 254 | `    agirlik = agirlik[:, :, np.newaxis]` | Ağırlık maskesine kanal boyutu ekler (üç renk kanalıyla çarpılabilsin diye). |
| 255 | `    sonuc = resim / 255 * (1 - agirlik) + yeni_rgb * agirlik` | Saçta yeni renk, başka yerde eski renk. |
| 256 | `    return (sonuc * 255).round().astype(np.uint8)` | Sonucu 0-255 tam sayı görüntü olarak döndürür. |
| 257 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 258 | `    kaynak_lab, _ = rengi_olc(goruntu[olcum_maskesi])` | Fotoğraftaki (ışığı düzeltilmemiş) saç rengi. |
| 259 | `    if beklenen_seviye == hedef_seviye:` | Hedefe ulaşılabiliyorsa aşağıdaki satır çalışır. |
| 260 | `        olasi_lab = hedef_lab` | Hedefe ulaşılabilir. |
| 261 | `    elif beklenen_seviye == sac_seviye:` | Saç açılamıyorsa aşağıdaki satır çalışır. |
| 262 | `        olasi_lab = np.array([sac_lab[0], hedef_lab[1], hedef_lab[2]])` | Açılamaz: açıklık aynı, yalnızca ton değişir. |
| 263 | `    else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 264 | `        olasi_lab = SEVIYE_LAB[beklenen_seviye - 1]` | Kısmen açılır: beklenen seviyenin doğal (sıcak) rengi. |
| 265 | `    kutudaki = saci_boya(goruntu, sac_maskesi, siniflar, kaynak_lab, hedef_lab)` | Saçı hedef renge boyanmış önizlemeyi üretir. |
| 266 | `    olasi = saci_boya(goruntu, sac_maskesi, siniflar, kaynak_lab, olasi_lab)` | Saçı olası sonuca boyanmış önizlemeyi üretir. |
| 267 | `    for sinif_no, sinif_adi in [(3, "yüz derisi (kaş, göz dahil)"), (4, "giysi")]:` | Yüz derisi ve giysi sınıfları için sırayla kontrol yapar. |
| 268 | `        degisen = np.sum(np.any(olasi != goruntu, axis=2) & (siniflar == sinif_no))` | Önizlemede rengi değişen piksel sayısı. |
| 269 | `        print(f"Önizlemede rengi değişen {sinif_adi} pikseli: {degisen}")` | Ekrana bilgi / sonuç yazar. |
| 270 | `    plt.figure(figsize=(15, 6))` | Belirtilen boyutta yeni bir çizim alanı açar. |
| 271 | `    for sira, (resim, baslik) in enumerate([(goruntu, "Şu anki saç"), (kutudaki, "Hedef renk saça uygulanırsa"), (olasi, f"Olası sonuç (~{beklenen_seviye}. seviye)")]):` | Üç görseli (şu anki, hedef, olası) başlıklarıyla sırayla dolaşır. |
| 272 | `        plt.subplot(1, 3, sira + 1)` | Çizim alanını 1 satır × 3 sütuna bölüp sıradaki kutuyu seçer. |
| 273 | `        plt.imshow(resim)` | Görüntüyü çizer. |
| 274 | `        plt.title(baslik)` | Çizimin başlığını yazar. |
| 275 | `        plt.axis("off")` | Eksen çizgilerini ve sayılarını gizler. |
| 276 | `    plt.suptitle("Yaklaşık önizleme - gerçek boyama sonucu değildir")` | Bütün çizimin üst başlığını yazar. |
| 277 | `    plt.show()` | Çizimi ekranda gösterir. |
| 278 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 279 | `    print("Saç bulunamadığı için önizleme yapılmadı.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 8. Analiz raporu: yüklenen fotoğraf ile program çıktısı yan yana, analizler altta (ayrıca PNG olarak kaydedilir)

| No | Kod | Açıklama |
|---|---|---|
| 280 | `def lab_rgb(lab):` | Tek bir Lab rengini ekranda gösterilebilir RGB'ye çeviren fonksiyonu tanımlar. |
| 281 | `    renk = cv2.cvtColor(np.array([[lab]], dtype=np.float32), cv2.COLOR_LAB2RGB)` | Tek bir Lab rengini RGB'ye (0-1) çevir. |
| 282 | `    return np.clip(renk[0, 0], 0, 1)` | Rengi 0-1 aralığına sıkıştırıp döndürür. |
| 283 | `satirlar = []` | Raporun alt kısmındaki yazılar. |
| 284 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 285 | `    satirlar.append(f"SAÇ: seviye {seviye_araligi}   \|   ton: {sac_tonu}")` | Raporun yazı kısmına bu satırı ekler. |
| 286 | `    satirlar.append(f"Saç bölgesi: fotoğrafın %{100 * olcum_maskesi.mean():.1f}'i   \|   ölçüme giren yüz pikseli: {np.sum(olcum_maskesi & (siniflar == 3))}, giysi pikseli: {np.sum(olcum_maskesi & (siniflar == 4))}")` | Raporun yazı kısmına bu satırı ekler. |
| 287 | `    satirlar.append(f"Işık düzeltmesi: {'yapıldı (beyaz referans)' if isik_duzeltildi else 'yapılmadı (beyaz referans yok)'}   \|   kişi sayısı: {max(kisi_sayisi, 1)}")` | Raporun yazı kısmına bu satırı ekler. |
| 288 | `    satirlar.append(f"HEDEF: seviye {hedef_seviye}, ton: {hedef_tonu}  ({hedef_kaynagi})")` | Raporun yazı kısmına bu satırı ekler. |
| 289 | `    satirlar.append(f"FARK: {seviye_farki:+d} seviye, ΔE = {delta_e:.1f}")` | Raporun yazı kısmına bu satırı ekler. |
| 290 | `    satirlar.append(f"OLASI SONUÇ: yaklaşık {beklenen_seviye}. seviye")` | Raporun yazı kısmına bu satırı ekler. |
| 291 | `    for cumle in cumleler:` | Açıklama cümlelerini sırayla dolaşır. |
| 292 | `        satirlar.extend(textwrap.wrap("- " + cumle, 95))` | Uzun cümleyi 95 karakterlik satırlara böl. |
| 293 | `    cikti_resmi = olasi` | Sağdaki görsel: olası sonuç önizlemesi. |
| 294 | `    cikti_basligi = f"Program çıktısı: olası sonuç (~{beklenen_seviye}. seviye)"` | Sağdaki görselin başlığını yazar. |
| 295 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 296 | `    satirlar.append("SONUÇ: Fotoğrafta saç bulunamadı; analiz yapılamadı.")` | Raporun yazı kısmına bu satırı ekler. |
| 297 | `    cikti_resmi = kanit` | Saç yoksa sağda bölütleme kanıtı gösterilir. |
| 298 | `    cikti_basligi = "Program çıktısı: bölütleme (saç bulunamadı)"` | Saç bulunamadığında sağdaki görselin başlığını yazar. |
| 299 | `fig = plt.figure(figsize=(14, 10))` | Rapor için 14×10 inç büyüklüğünde bir çizim alanı açar. |
| 300 | `ust_sol = fig.add_axes([0.02, 0.42, 0.47, 0.48])` | [sol, alt, genişlik, yükseklik] (0-1 oran). |
| 301 | `ust_sag = fig.add_axes([0.51, 0.42, 0.47, 0.48])` | Sağ üstte ikinci görsel için alan açar. |
| 302 | `alt = fig.add_axes([0.02, 0.0, 0.96, 0.40])` | Altta renk kareleri ve yazılar için geniş bir alan açar. |
| 303 | `ust_sol.imshow(goruntu)` | Sol üste yüklenen fotoğrafı çizer. |
| 304 | `ust_sol.set_title("Yüklenen fotoğraf")` | Sol görselin başlığını yazar. |
| 305 | `ust_sag.imshow(cikti_resmi)` | Sağ üste program çıktısını çizer. |
| 306 | `ust_sag.set_title(cikti_basligi)` | Sağ görselin başlığını yazar. |
| 307 | `for eksen in (ust_sol, ust_sag, alt):` | Üç alanı sırayla dolaşır. |
| 308 | `    eksen.axis("off")` | Alanın eksen çizgilerini ve sayılarını gizler. |
| 309 | `alt.set_xlim(0, 1)` | Alt alanın yatay ölçeğini 0-1 yapar (konumlar oranla verilsin diye). |
| 310 | `alt.set_ylim(0, 1)` | Alt alanın dikey ölçeğini 0-1 yapar. |
| 311 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 312 | `    for sira, (lab, etiket) in enumerate([(sac_lab, "Şu anki saç"), (hedef_lab, "Hedef renk"), (olasi_lab, "Olası sonuç")]):` | Üç rengi (şu anki, hedef, olası) adlarıyla sırayla dolaşır. |
| 313 | `        alt.add_patch(Rectangle((0.01 + 0.12 * sira, 0.65), 0.10, 0.28, color=lab_rgb(lab)))` | Solda renk karesi. |
| 314 | `        alt.text(0.06 + 0.12 * sira, 0.61, etiket, ha="center", va="top", fontsize=9)` | Karenin altına adı. |
| 315 | `for sira, satir in enumerate(satirlar):` | Raporun yazı satırlarını sırayla dolaşır. |
| 316 | `    alt.text(0.38, 0.95 - 0.07 * sira, satir, fontsize=10, va="top")` | Sağda yazılar, alt alta. |
| 317 | `fig.suptitle("Saç Rengi Ölçer - Analiz Raporu (önizleme yaklaşıktır, gerçek boyama sonucu değildir)", fontsize=13)` | Bütün çizimin üst başlığını yazar. |
| 318 | `os.makedirs("ciktilar", exist_ok=True)` | Rapor klasörü yoksa oluştur. |
| 319 | `rapor_yolu = "ciktilar/" + FOTOGRAF.replace("\\", "/").split("/")[-1].rsplit(".", 1)[0] + "_analiz.png"` | Fotoğrafın adından (uzantısız) rapor dosyasının yolunu oluşturur: ciktilar/<ad>_analiz.png. |
| 320 | `fig.savefig(rapor_yolu, dpi=120, bbox_inches="tight")` | Raporu PNG olarak kaydet. |
| 321 | `plt.show()` | Çizimi ekranda gösterir. |
| 322 | `print(f"Rapor kaydedildi: {rapor_yolu}")` | Ekrana bilgi / sonuç yazar. |

## Hücre 9. Sentetik test (fotoğraf gerekmez)

| No | Kod | Açıklama |
|---|---|---|
| 323 | `TEST_A4 = (0.75, 0.0, 1.0, 0.25)` | Test görüntüsünde kağıdın yeri (sağ üst). |
| 324 | `ISIKLAR = {"normal": (1.0, 1.0, 1.0), "sarı": (1.0, 0.9, 0.7), "mavi": (0.75, 0.9, 1.0), "loş": (0.5, 0.5, 0.5)}` | Test edilecek 4 ışığın R, G, B çarpanlarını tanımlar. |
| 325 | `for isik_adi, kazanc in ISIKLAR.items():` | Her ışığı adı ve çarpanlarıyla sırayla dolaşır. |
| 326 | `    dogru = np.array([0, 0])` | Doğru bulunan renk sayısı: [düzeltme kapalı, açık]. |
| 327 | `    for i in range(10):` | 10 seviye rengini sırayla dener (i: 0-9). |
| 328 | `        test = np.full((40, 40, 3), SEVIYE_RGB[i], dtype=np.float32)` | Düz saç rengi (gerçek seviye: i + 1). |
| 329 | `        test[0:10, 30:40] = 255` | Sağ üst köşeye beyaz kağıt. |
| 330 | `        bozuk = np.clip(test * kazanc, 0, 255).astype(np.uint8)` | Işık bozulması. |
| 331 | `        duzeltilmis = isik_duzelt(bozuk, TEST_A4)` | Bozuk görüntüye köşedeki kağıda göre ışık düzeltmesi uygular. |
| 332 | `        lab_kapali, seviye_kapali = rengi_olc(bozuk[10:, 0:30])` | Kağıt olmayan bölge = saç. |
| 333 | `        lab_acik, seviye_acik = rengi_olc(duzeltilmis[10:, 0:30])` | Düzeltilmiş görüntüdeki saç bölgesini ölçer. |
| 334 | `        dogru += [seviye_kapali == i + 1, seviye_acik == i + 1]` | Doğru bulunduysa 1 ekle (True = 1). |
| 335 | `    print(f"{isik_adi:6} ışık \| doğru seviye: düzeltme kapalı {dogru[0]}/10, açık {dogru[1]}/10")` | Ekrana bilgi / sonuç yazar. |

## Hücre 10. Toplu test: "fotograflar" klasöründeki tüm fotoğrafları aynı yöntemle analiz et ve tablo halinde yaz

| No | Kod | Açıklama |
|---|---|---|
| 336 | `dosyalar = sorted(glob.glob("fotograflar/*.jpg") + glob.glob("fotograflar/*.jpeg") + glob.glob("fotograflar/*.png") + glob.glob("fotograflar/*.webp"))` | Klasördeki jpg, jpeg, png ve webp dosyalarını bulur ve alfabetik sıralar. |
| 337 | `if len(dosyalar) == 0:` | Klasörde hiç fotoğraf yoksa aşağıdaki mesaj yazılır. |
| 338 | `    print("'fotograflar' klasöründe fotoğraf yok. Test için birkaç kişi fotoğrafı ekle (jpg, png, webp).")` | Ekrana bilgi / sonuç yazar. |
| 339 | `print(f"{'Dosya':28} {'Kişi':>4} {'Saç %':>6} {'Yüz px':>7} {'Seviye':>6}  Ton / Not")` | Ekrana bilgi / sonuç yazar. |
| 340 | `kartlar = []` | Görsel kartlar için: (ad, saç işaretli fotoğraf, başlık). |
| 341 | `for dosya in dosyalar:` | Fotoğrafları sırayla dolaşır. |
| 342 | `    resim_bgr = cv2.imread(dosya)` | Sıradaki fotoğrafı okur. |
| 343 | `    ad = dosya.replace("\\", "/").split("/")[-1][:28]` | Yalnızca dosya adı. |
| 344 | `    if resim_bgr is None:` | Görsel okunamadıysa aşağıdaki satır çalışır. |
| 345 | `        print(f"{ad:28} okunamadı")` | Ekrana bilgi / sonuç yazar. |
| 346 | `        continue` | Bu dosyayı bırakıp sıradakine geçer. |
| 347 | `    resim = cv2.cvtColor(resim_bgr, cv2.COLOR_BGR2RGB)` | Görseli BGR'den RGB'ye çevirir. |
| 348 | `    olcum, _, siniflar_t, kisi = sac_maskesi_bul(resim)` | Aynı saç bulma fonksiyonu. |
| 349 | `    if olcum.sum() < MIN_SAC_PIKSELI:` | Fotoğrafta yeterli saç yoksa aşağıdaki satırlar çalışır. |
| 350 | `        print(f"{ad:28} {kisi:>4} {100 * olcum.mean():>6.1f} {'-':>7} {'-':>6}  saç bulunamadı")` | Ekrana bilgi / sonuç yazar. |
| 351 | `        kartlar.append((ad, resim, "saç bulunamadı"))` | Görsel kartlar listesine bu fotoğrafı ekler. |
| 352 | `        continue` | Bu dosyayı bırakıp sıradakine geçer. |
| 353 | `    lab_t, seviye_t = rengi_olc(resim[olcum])` | Işık düzeltmesi olmadan ölçüm. |
| 354 | `    yuz_px = np.sum(olcum & (siniflar_t == 3))` | Ölçüme giren yüz pikseli (0 olmalı). |
| 355 | `    ton_t = tonu_bul(lab_t, seviye_t)` | Bu fotoğraftaki saçın tonunu bulur. |
| 356 | `    print(f"{ad:28} {kisi:>4} {100 * olcum.mean():>6.1f} {yuz_px:>7} {seviye_t:>6}  {ton_t}")` | Ekrana bilgi / sonuç yazar. |
| 357 | `    isaretli = resim.copy()` | Saçı yeşille işaretlemek için fotoğrafın bir kopyasını alır. |
| 358 | `    isaretli[olcum] = (0.5 * isaretli[olcum] + 0.5 * np.array([0, 220, 0])).astype(np.uint8)` | Ölçülen saçı yeşile boya (yarı saydam). |
| 359 | `    kartlar.append((ad, isaretli, f"seviye {seviye_t}, {ton_t.split(' (')[0]}"))` | Görsel kartlar listesine bu fotoğrafı ekler. |
| 360 | `if len(kartlar) > 0:` | En az bir kart varsa görsel kartları çizer. |
| 361 | `    sutun = min(4, len(kartlar))` | En fazla 4 kart yan yana. |
| 362 | `    satir_sayisi = (len(kartlar) + sutun - 1) // sutun` | Gereken satır sayısı (yukarı yuvarlama). |
| 363 | `    plt.figure(figsize=(4 * sutun, 4 * satir_sayisi))` | Kart sayısına göre büyüklükte bir çizim alanı açar. |
| 364 | `    for sira, (ad, resim_k, baslik) in enumerate(kartlar):` | Kartları sırayla dolaşır. |
| 365 | `        plt.subplot(satir_sayisi, sutun, sira + 1)` | Izgaradaki sıradaki kutuyu seçer. |
| 366 | `        plt.imshow(resim_k)` | Saçı işaretli fotoğrafı çizer. |
| 367 | `        plt.title(f"{ad}\n{baslik}", fontsize=9)` | Çizimin başlığını yazar. |
| 368 | `        plt.axis("off")` | Eksen çizgilerini ve sayılarını gizler. |
| 369 | `    plt.suptitle("Toplu test: yeşil = ölçülen saç")` | Bütün çizimin üst başlığını yazar. |
| 370 | `    plt.show()` | Çizimi ekranda gösterir. |

## Prova soruları

Rastgele satırlar seç ve şu sorulara cevap ver:
1. 3. hücrede `siniflar == 1` ne demek? Neden 1?
2. `cv2.morphologyEx(..., cv2.MORPH_OPEN, ...)` ne işe yarar? Aşındırma (`erode`) ile farkı ne?
3. `lab_cevir` içinde neden 255'e bölüyoruz?
4. `np.median(lab, axis=0)` ne hesaplar? Neden ortalama değil?
5. `np.argmin(uzakliklar) + 1` neden +1?
6. `tonu_bul` içinde `doygunluk` ve `renk_acisi` nedir?
7. `boyama_yorumu` içinde `fark <= 2` durumunda neden hedefe ulaşılır deniyor?
8. `saci_boya` içinde `agirlik[(siniflar >= 2)] = 0` satırı neden kaş ve yüzün değişmediğini garanti eder?
9. `kazanc = 255 / referans` ışığı nasıl düzeltir?
10. Birden fazla kişi varsa hangi satırlar diğer kişinin saçını çıkarır?
