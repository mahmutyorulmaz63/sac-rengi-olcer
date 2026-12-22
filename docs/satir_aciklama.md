# Satır Açıklama Kartı

Hocaya giden notebook'taki (`sac_rengi_olcer.ipynb`) **her kod satırı** ve tek cümlelik açıklaması. Satır numaraları notebook'un başından itibaren sayılır (boş satırlar sayılmaz). Sunum provası için: bir satır seç, kapat, açıklamasını sesli söyle.

## Hücre 1. Ayarlar (Saç Rengi Ölçer - sadece bu hücre değiştirilir)

| No | Kod | Açıklama |
|---|---|---|
| 1 | `import os` | Kütüphaneyi içe aktarır: klasör oluşturmak için (rapor kaydı). |
| 2 | `import textwrap` | Kütüphaneyi içe aktarır: uzun açıklama cümlelerini satırlara bölmek için (rapor). |
| 3 | `import cv2` | Kütüphaneyi içe aktarır: görüntü işleme. |
| 4 | `import numpy as np` | Kütüphaneyi içe aktarır: sayısal işlemler. |
| 5 | `import matplotlib.pyplot as plt` | Kütüphaneyi içe aktarır: ekranda gösterme. |
| 6 | `from matplotlib.patches import Rectangle` | Kütüphaneyi içe aktarır: rapordaki renk kareleri için. |
| 7 | `try:` | Mediapipe kurulu değilse program durmasın. |
| 8 | `    import mediapipe as mp` | Google'ın hazır görüntü modelleri (saç bölütleme için). |
| 9 | `    from mediapipe.tasks import python as mp_gorev` | MediaPipe'ın model ayarları (BaseOptions) bölümünü `mp_gorev` adıyla içe aktarır. |
| 10 | `    from mediapipe.tasks.python import vision` | MediaPipe'ın görüntü modelleri (bölütleyici) bölümünü içe aktarır. |
| 11 | `    MEDIAPIPE_VAR = True` | mediapipe başarıyla yüklendi diye işaretler. |
| 12 | `except ImportError:` | mediapipe kurulu değilse (içe aktarma hatası) aşağıdaki satırlar çalışır; program durmaz. |
| 13 | `    MEDIAPIPE_VAR = False` | mediapipe olmadığını işaretler; saç otomatik bulunamayacak. |
| 14 | `    print("UYARI: 'mediapipe' paketi kurulu değil; saç otomatik bulunamayacak. Kurmak için: pip install mediapipe  (kurmadan devam edersen SAC_KUTUSU ile saç bölgesini elle verebilirsin)")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 15 | `FOTOGRAF = "fotograflar/foto.jpg"` | Analiz edilecek fotoğraf: "fotograflar" klasörüne koyup adını buraya yaz (selfie, portre veya saç fotoğrafı). |
| 16 | `A4_KUTUSU = None` | Fotoğrafta beyaz kağıt / beyaz duvar varsa yeri: (sol, üst, sağ, alt), 0-1 oran; yoksa None. |
| 17 | `SAC_KUTUSU = None` | Model saç bulamazsa elle verilecek saç bölgesi (aynı biçimde); None ise analiz durur. |
| 18 | `BOYA_RENGI = "karamel"` | Hedef renk: aşağıdaki RENK_ADLARI'ndan bir ad (ör. "yeşil") veya RGB sayıları (ör. (180, 120, 60)); BOYA_GORSELI verilirse kullanılmaz. |
| 19 | `BOYA_GORSELI = None` | Hedef renk için görsel: boya kutusu / renk kartelası / modelin fotoğrafı, ör. "fotograflar/boya.jpg". |
| 20 | `ONCEDEN_BOYALI = False` | Saç daha önce boyandıysa True (boya, eski boyayı açmaz). |
| 21 | `MODEL = "modeller/selfie_multiclass_256x256.tflite"` | Saç / yüz / giysi / arka planı ayıran hazır model. |
| 22 | `MIN_SAC_PIKSELI = 500` | Ölçülecek saç pikseli bundan azsa "saç bulunamadı". |
| 23 | `ORNEK_FOTOGRAF = "ornek/ornek_sac.png"` | Fotoğraf okunamazsa kullanılan örnek (sentetik, insan yok). |
| 24 | `ORNEK_SAC_KUTUSU = (0.30, 0.25, 0.70, 0.75)` | Örnek görüntüdeki saçın yeri. |
| 25 | `ORNEK_A4_KUTUSU = (0.80, 0.05, 0.95, 0.25)` | Örnek görüntüdeki beyaz kağıdın yeri. |
| 26 | `RENK_ADLARI = {` | BOYA_RENGI'ne yazılabilecek adlar ve yaklaşık RGB değerleri (marka standardı değil). |
| 27 | `    "siyah": (25, 20, 20), "koyu kahve": (55, 35, 25), "kahve": (95, 60, 40), "açık kahve": (140, 95, 60),` | Koyu tonlar. |
| 28 | `    "karamel": (180, 120, 60), "koyu sarı": (190, 150, 95), "sarı": (220, 185, 120), "açık sarı": (235, 210, 150),` | Açık tonlar. |
| 29 | `    "küllü sarı": (200, 190, 170), "platin": (230, 225, 210), "gri": (160, 160, 160), "beyaz": (235, 235, 235),` | Küllü / gri. |
| 30 | `    "bakır": (185, 95, 45), "kızıl": (160, 50, 30), "bordo": (100, 20, 35), "turuncu": (230, 120, 40),` | Kızıl tonlar. |
| 31 | `    "mor": (120, 40, 140), "pembe": (230, 110, 160), "mavi": (40, 80, 180), "yeşil": (40, 140, 70)}` | Fantezi renkler. |

## Hücre 2. Fotoğrafı yükle

| No | Kod | Açıklama |
|---|---|---|
| 32 | `def kutu_gecerli_mi(kutu):` | Bir oran kutusunun geçerli olup olmadığını kontrol eden fonksiyonu tanımlar. |
| 33 | `    sol, ust, sag, alt = kutu` | Kutudaki 4 oranı (sol, üst, sağ, alt) ayrı değişkenlere açar. |
| 34 | `    return 0 <= sol < sag <= 1 and 0 <= ust < alt <= 1` | Oranlar 0-1 arasında, sol < sağ, üst < alt. |
| 35 | `def resim_oku(yol):` | `cv2.imread` Türkçe karakterli yolu (ç, ş, ğ, ı...) okuyamaz; dosyayı bayt olarak okuyup çözeriz. |
| 36 | `    try:` | Aşağıdaki satırları dener; hata olursa except kısmına geçer. |
| 37 | `        veri = np.fromfile(yol, dtype=np.uint8)` | Dosyayı bayt dizisi olarak okur (Türkçe karakterli yollarda da çalışır). |
| 38 | `    except OSError:` | Dosya yok / klasör / erişilemiyor. |
| 39 | `        return None` | Okunamadığını bildirir (None). |
| 40 | `    return cv2.imdecode(veri, cv2.IMREAD_COLOR) if veri.size > 0 else None` | Boş dosya ya da bozuk/desteklenmeyen biçim: None. |
| 41 | `goruntu_bgr = resim_oku(FOTOGRAF)` | OpenCV fotoğrafı BGR sırasıyla okur; okuyamazsa None döner. |
| 42 | `if goruntu_bgr is None:` | Fotoğraf okunamadıysa (dosya yok veya bozuk) aşağıdaki satırlar çalışır. |
| 43 | `    if os.path.isfile(FOTOGRAF):` | Dosya var ama okunamıyor. |
| 44 | `        print(f"UYARI: '{FOTOGRAF}' okunamadı (bozuk veya desteklenmeyen biçim). Örnek görüntü kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 45 | `    else:` | Dosya yok: henüz fotoğraf eklenmemiş. |
| 46 | `        print(f"Not: '{FOTOGRAF}' bulunamadı. Kendi fotoğrafını 'fotograflar' klasörüne koyup adını 1. hücredeki FOTOGRAF satırına yaz. Şimdilik örnek görüntü gösteriliyor.")` | Ekrana bilgi / sonuç yazar. |
| 47 | `    FOTOGRAF = ORNEK_FOTOGRAF` | Fotoğraf yolunu örnek görüntüyle değiştirir. |
| 48 | `    goruntu_bgr = resim_oku(FOTOGRAF)` | Fotoğrafı `resim_oku` ile okur. |
| 49 | `TR_HARF = str.maketrans("ÇĞIİÖŞÜçğıöşü", "CGIIOSUcgiosu")` | "Yeşil", "YESIL", "yesil" aynı sayılsın diye Türkçe harfleri sadeleştirir. |
| 50 | `if isinstance(BOYA_RENGI, str):` | Renk adıyla yazıldıysa tablodan RGB değerini bul. |
| 51 | `    sade_adlar = {ad.translate(TR_HARF).lower(): rgb for ad, rgb in RENK_ADLARI.items()}` | Tablodaki adların sade (Türkçe harfsiz, küçük harfli) hâlleriyle bir arama sözlüğü kurar. |
| 52 | `    BOYA_RENGI = sade_adlar.get(" ".join(BOYA_RENGI.translate(TR_HARF).lower().split()), BOYA_RENGI)` | Bulunamazsa yazı olarak kalır, aşağıda uyarı verilir. |
| 53 | `renk_dogru = isinstance(BOYA_RENGI, (tuple, list)) and len(BOYA_RENGI) == 3` | (R, G, B): üç değer olmalı. |
| 54 | `renk_dogru = renk_dogru and all(isinstance(d, (int, float)) and 0 <= d <= 255 for d in BOYA_RENGI)` | Her biri 0-255 arası sayı. |
| 55 | `if not renk_dogru:` | Renk geçersizse uyarı verilecek. |
| 56 | `    print(f"UYARI: BOYA_RENGI = {BOYA_RENGI!r} geçersiz. Şu adlardan biri ya da 0-255 arası üç sayı olmalı: {', '.join(RENK_ADLARI)}. Varsayılan renk (karamel) kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 57 | `    BOYA_RENGI = (180, 120, 60)` | Geçersiz renk yerine varsayılan karamel rengi (180, 120, 60) kullanılır. |
| 58 | `if FOTOGRAF == ORNEK_FOTOGRAF:` | Örnek görüntüde insan yok: saç ve kağıt için hazır kutuları kullan. |
| 59 | `    SAC_KUTUSU = ORNEK_SAC_KUTUSU` | Örnek görüntüdeki saçın hazır kutusunu kullanır. |
| 60 | `    A4_KUTUSU = ORNEK_A4_KUTUSU` | Örnek görüntüdeki beyaz kağıdın hazır kutusunu kullanır. |
| 61 | `goruntu = cv2.cvtColor(goruntu_bgr, cv2.COLOR_BGR2RGB)` | Ekranda doğru renk için RGB'ye çevir. |
| 62 | `yukseklik, genislik = goruntu.shape[:2]` | Görüntünün piksel cinsinden yüksekliğini ve genişliğini alır. |
| 63 | `print(f"Fotoğraf: {FOTOGRAF}  ({genislik} x {yukseklik} piksel)")` | Ekrana bilgi / sonuç yazar. |
| 64 | `if np.array_equal(goruntu[:, :, 0], goruntu[:, :, 1]) and np.array_equal(goruntu[:, :, 1], goruntu[:, :, 2]):` | Üç kanal aynıysa fotoğraf siyah-beyazdır. |
| 65 | `    print("UYARI: Fotoğraf siyah-beyaz; saçın tonu ölçülemez, seviye yalnızca açıklığa göre yaklaşık bulunur.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 66 | `if A4_KUTUSU is not None and not kutu_gecerli_mi(A4_KUTUSU):` | Bir A4 kutusu verilmiş ama geçersizse aşağıdaki satırlar çalışır. |
| 67 | `    print("UYARI: A4_KUTUSU geçersiz (0-1 arası olmalı, sol < sağ, üst < alt). Işık düzeltmesi yapılmayacak.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 68 | `    A4_KUTUSU = None` | Kağıdı yok sayar; ışık düzeltmesi yapılmaz. |

## Hücre 3. Saç maskesi: fotoğrafta YALNIZCA saç piksellerini bul (kaş, göz, ten, sakal, giysi, arka plan hariç)

| No | Kod | Açıklama |
|---|---|---|
| 69 | `bolutleyici = None` | Model kullanılamazsa None kalır. |
| 70 | `if MEDIAPIPE_VAR and os.path.isfile(MODEL):` | mediapipe kuruluysa ve model dosyası varsa modeli yükler. |
| 71 | `    model_verisi = open(MODEL, "rb").read()` | Modeli bayt olarak oku (Türkçe karakterli yollarda da çalışır). |
| 72 | `    temel_ayar = mp_gorev.BaseOptions(model_asset_buffer=model_verisi)` | Modelin temel ayarını oluşturur: model dosyanın baytlarından yüklenecek. |
| 73 | `    secenekler = vision.ImageSegmenterOptions(base_options=temel_ayar, output_category_mask=True, output_confidence_masks=True)` | Modelden hem piksel sınıflarını hem de saç olasılıklarını ister. |
| 74 | `    bolutleyici = vision.ImageSegmenter.create_from_options(secenekler)` | Model bir kez yüklenir, her fotoğrafta kullanılır. |
| 75 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 76 | `    print(f"UYARI: Saç bölütleme modeli kullanılamıyor (mediapipe kurulu değil veya '{MODEL}' bulunamadı). Saç yalnızca elle verilen SAC_KUTUSU ile ölçülebilir.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 77 | `def sac_maskesi_bul(resim):` | Bir fotoğraftaki saç maskesini bulan fonksiyonu tanımlar. |
| 78 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 79 | `    if bolutleyici is None:` | Model yoksa: hiç saç bulunamadı say (her piksel "arka plan"). |
| 80 | `        bos = np.zeros((boy, en), dtype=bool)` | Fotoğrafla aynı boyutta, hiç saç içermeyen (tamamen False) bir maske oluşturur. |
| 81 | `        return bos, bos, np.zeros((boy, en), dtype=np.uint8), 0` | Model yokken: boş ölçüm ve saç maskesi, hepsi 'arka plan' olan sınıflar ve 0 kişi döndürür. |
| 82 | `    sonuc = bolutleyici.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(resim)))` | Görüntüyü MediaPipe biçimine çevirip modele verir; model her pikseli sınıflandırır. |
| 83 | `    siniflar = np.squeeze(sonuc.category_mask.numpy_view())` | Her piksel: 0 arka plan, 1 saç, 2 vücut derisi, 3 yüz derisi, 4 giysi, 5 diğer. |
| 84 | `    sac = ((np.squeeze(sonuc.confidence_masks[1].numpy_view()) > 0.15) & (siniflar < 2)).astype(np.uint8)` | Saç olasılığı %15'ten yüksek pikseller (ince uçlar da gelsin); ten, yüz ve giysi hariç. |
| 85 | `    cekirdek = max(3, min(boy, en) // 100)` | Temizleme boyutu fotoğrafın boyutuna göre (kısa kenarın %1'i). |
| 86 | `    sac = cv2.morphologyEx(sac, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))` | Açma: küçük gürültü noktalarını sil (küçük çekirdek ince uçları korur). |
| 87 | `    _, yuz_etiketleri, yuz_bilgi, _ = cv2.connectedComponentsWithStats((siniflar == 3).astype(np.uint8))` | Yüz derisi parçaları. |
| 88 | `    yuz_alanlari = yuz_bilgi[1:, cv2.CC_STAT_AREA]` | 0. parça arka plan; geri kalanlar yüz parçaları. |
| 89 | `    kisi_sayisi = int(np.sum((yuz_alanlari > 0.1 * yuz_alanlari.max(initial=0)) & (yuz_alanlari > 0.002 * siniflar.size)))` | En büyük yüzün %10'undan ve fotoğrafın %0.2'sinden büyük parçalar = kişi. |
| 90 | `    if kisi_sayisi > 1:` | Fotoğrafta birden fazla kişi varsa aşağıdaki satırlar çalışır. |
| 91 | `        ana_yuz = np.argmax(yuz_alanlari) + 1` | En büyük yüz = ana kişi. |
| 92 | `        ana_yuz_cevresi = (yuz_etiketleri == ana_yuz).astype(np.uint8)` | Yalnızca ana yüzün piksellerinden oluşan bir maske yapar (1 = ana yüz). |
| 93 | `        ana_yuz_cevresi = cv2.dilate(ana_yuz_cevresi, np.ones((10 * cekirdek, 10 * cekirdek), np.uint8))` | Yüzü biraz büyüt (saç çizgisine değsin). |
| 94 | `        _, sac_etiketleri = cv2.connectedComponents(sac)` | Saç maskesini birbirinden ayrı parçalara böl. |
| 95 | `        degen_parcalar = np.unique(sac_etiketleri[(ana_yuz_cevresi > 0) & (sac > 0)])` | Ana yüze değen saç parçaları. |
| 96 | `        sac = np.isin(sac_etiketleri, degen_parcalar[degen_parcalar > 0]).astype(np.uint8)` | Yalnızca onları tut. |
| 97 | `    olcum = cv2.erode(sac & (siniflar == 1), np.ones((3 * cekirdek, 3 * cekirdek), np.uint8)) > 0` | Ölçüm: yalnızca kesin saç pikselleri, kenarı aşındırılmış (arka planla karışan tel uçları ölçülmesin). |
| 98 | `    return olcum, sac > 0, siniflar, kisi_sayisi` | Ölçüm maskesini, saç maskesini, piksel sınıflarını ve kişi sayısını döndürür. |
| 99 | `olcum_maskesi, sac_maskesi, siniflar, kisi_sayisi = sac_maskesi_bul(goruntu)` | Fonksiyonu yüklenen fotoğrafa uygular ve dört sonucu değişkenlere alır. |
| 100 | `if kisi_sayisi > 1:` | Fotoğrafta birden fazla kişi varsa aşağıdaki satırlar çalışır. |
| 101 | `    print(f"UYARI: Fotoğrafta {kisi_sayisi} kişi var; yalnızca en büyük yüzün (ana kişinin) saçı ölçülecek.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 102 | `model_buldu = olcum_maskesi.sum() >= MIN_SAC_PIKSELI` | Model yeterli saç buldu mu?. |
| 103 | `analiz_var = True` | Analiz yapılabilecek mi?. |
| 104 | `if model_buldu:` | Model yeterli saç bulduysa aşağıdaki satırlar çalışır. |
| 105 | `    print(f"Saç bulundu: fotoğrafın %{100 * olcum_maskesi.mean():.1f}'i ölçülecek.")` | Ekrana bilgi / sonuç yazar. |
| 106 | `    if olcum_maskesi.mean() < 0.005:` | Saç fotoğrafın %0.5'inden azsa. |
| 107 | `        print("UYARI: Görünen saç çok az; sonuç güvenilir olmayabilir. Saçın daha çok göründüğü bir fotoğraf dene.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 108 | `elif SAC_KUTUSU is not None and kutu_gecerli_mi(SAC_KUTUSU):` | Saç bulunamadı ama elle geçerli bir saç kutusu verildiyse aşağıdaki satırlar çalışır. |
| 109 | `    print("UYARI: Model yeterli saç bulamadı; elle verilen SAC_KUTUSU kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 110 | `    sol, ust, sag, alt = SAC_KUTUSU` | Saç kutusunun 4 oranını ayrı değişkenlere açar. |
| 111 | `    olcum_maskesi = np.zeros(siniflar.shape, dtype=bool)` | Fotoğrafla aynı boyutta, tamamen 'yanlış' (False) bir maske oluşturur. |
| 112 | `    olcum_maskesi[int(ust * yukseklik):int(alt * yukseklik), int(sol * genislik):int(sag * genislik)] = True` | Oranları piksele çevirip kutunun içini 'doğru' (True) yapar; ölçüm bu kutudan yapılacak. |
| 113 | `    sac_maskesi = olcum_maskesi.copy()` | Önizleme için saç maskesini de aynı kutu yapar. |
| 114 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 115 | `    print("SONUÇ: Fotoğrafta saç bulunamadı (saç görünmüyor, şapka/bone, kel veya insan yok). Analiz yapılamadı.\nİstersen 1. hücrede SAC_KUTUSU ile saç bölgesini elle verebilirsin.")` | Saç bulunamadığını kullanıcıya yazar. |
| 116 | `    analiz_var = False` | Analizin yapılamayacağını işaretler; sonraki hücreler ölçüm yapmadan atlanır. |
| 117 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 118 | `    parlak_oran = np.mean(goruntu[olcum_maskesi].max(axis=1) >= 250)` | Saç piksellerinden kaçı "patlamış" (beyaza doymuş)?. |
| 119 | `    if parlak_oran > 0.10:` | Saç piksellerinin %10'undan fazlası patlamışsa aşağıdaki uyarı verilir. |
| 120 | `        print(f"UYARI: Saçın %{100 * parlak_oran:.0f}'i aşırı parlak (flaş veya güçlü ışık); sonuç olduğundan açık çıkabilir.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 121 | `    for sinif_no, sinif_adi in [(3, "yüz derisi (kaş, göz, sakal dahil)"), (4, "giysi"), (0, "arka plan")]:` | Yüz derisi, giysi ve arka plan sınıfları için sırayla kontrol yapar. |
| 122 | `        karisan = np.sum(olcum_maskesi & (siniflar == sinif_no))` | Hem ölçülecek hem bu sınıfta olan piksel sayısı. |
| 123 | `        print(f"Ölçüme giren {sinif_adi} pikseli: {karisan}")` | Ekrana bilgi / sonuç yazar. |
| 124 | `renkli = goruntu.copy()` | Kanıt görselini boyamak için fotoğrafın bir kopyasını alır. |
| 125 | `renkli[siniflar == 3] = (255, 140, 0)` | Yüz derisi turuncu. |
| 126 | `renkli[siniflar == 4] = (0, 80, 255)` | Giysi mavi. |
| 127 | `renkli[sac_maskesi] = np.where(olcum_maskesi[sac_maskesi, np.newaxis], (0, 220, 0), (255, 255, 0))` | Ölçülen saç yeşil, ölçüme katılmayan saç kenarı ve uçları sarı. |
| 128 | `kanit = cv2.addWeighted(goruntu, 0.5, renkli, 0.5, 0)` | Iki görüntüyü yarı yarıya karıştır. |
| 129 | `plt.figure(figsize=(12, 6))` | Geniş çizim alanı. |
| 130 | `plt.imshow(np.hstack([goruntu, kanit]))` | Fotoğrafı ve kanıt görselini yan yana birleştirip çizer. |
| 131 | `plt.title("Solda: fotoğraf \| Sağda: yeşil = ölçülen saç, sarı = saçın ölçülmeyen kenarı, turuncu = yüz, mavi = giysi")` | Çizimin başlığını yazar. |
| 132 | `plt.axis("off")` | Eksen çizgilerini ve sayılarını gizler. |
| 133 | `plt.show()` | Çizimi ekranda gösterir. |

## Hücre 4. Işık düzeltmesi (beyaz dengesi)

| No | Kod | Açıklama |
|---|---|---|
| 134 | `def isik_duzelt(resim, a4_kutusu):` | Beyaz referansa göre ışığı düzelten fonksiyonu tanımlar. |
| 135 | `    resim = resim.astype(np.float32)` | Çarpma için ondalıklı sayıya çevir. |
| 136 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 137 | `    k_sol, k_ust, k_sag, k_alt = a4_kutusu` | Kağıt kutusunun 4 oranını ayrı değişkenlere açar. |
| 138 | `    kagit = resim[int(k_ust * boy):int(k_alt * boy), int(k_sol * en):int(k_sag * en)]` | Oranları piksele çevirip kağıt bölgesini keser. |
| 139 | `    referans = np.maximum(kagit.mean(axis=(0, 1)), 1)` | Kağıdın ortalama rengi (R, G, B); 0'a bölmemek için en az 1. |
| 140 | `    return np.clip(resim * (255 / referans), 0, 255).astype(np.uint8)` | Her kanalı, kağıt 255 (tam beyaz) olacak şekilde ölçekle. |
| 141 | `def beyaz_kagit_bul(resim, siniflar):` | Fotoğraftaki beyaz kağıdı otomatik bulan fonksiyonu tanımlar. |
| 142 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 143 | `    gri = cv2.cvtColor(resim, cv2.COLOR_RGB2GRAY)` | Parlaklık görüntüsü. |
| 144 | `    esik = 0.85 * np.percentile(gri, 99.5)` | Fotoğrafın en parlak bölgesine yakın pikseller kağıt adayı. |
| 145 | `    aday = (gri >= esik) & ((siniflar == 0) \| (siniflar == 5))` | Yalnızca arka plan / eşya; saç, ten, giysi değil. |
| 146 | `    aday = cv2.morphologyEx(aday.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))` | Küçük parlak noktaları sil. |
| 147 | `    konturlar, _ = cv2.findContours(aday, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)` | Parlak bölgelerin dış çizgileri. |
| 148 | `    for kontur in sorted(konturlar, key=cv2.contourArea, reverse=True):` | En büyükten küçüğe. |
| 149 | `        alan = cv2.contourArea(kontur)` | Bölgenin alanını (piksel sayısı) hesaplar. |
| 150 | `        if alan < 0.01 * boy * en:` | Fotoğrafın %1'inden küçükse kağıt sayılmaz (gerisi daha da küçük). |
| 151 | `            break` | Bölgeler büyükten küçüğe sıralı olduğu için gerisine bakmadan döngüden çıkar. |
| 152 | `        x, y, w, h = cv2.boundingRect(kontur)` | Bölgeyi saran dikdörtgen. |
| 153 | `        if x <= 2 or y <= 2 or x + w >= en - 2 or y + h >= boy - 2:` | Resmin kenarına değiyorsa duvar/fon olabilir: atla. |
| 154 | `            continue` | Bu öğeyi (dosya veya bölge) atlayıp döngüdeki sıradakine geçer. |
| 155 | `        kose = cv2.approxPolyDP(kontur, 0.03 * cv2.arcLength(kontur, True), True)` | Çizgiyi köşelere indirge. |
| 156 | `        if len(kose) == 4 and alan / (w * h) >= 0.8:` | 4 köşeli ve dikdörtgeni dolduruyorsa: kağıt. |
| 157 | `            pay_x, pay_y = 0.15 * w, 0.15 * h` | Kenarlardaki gölgeden kaçınmak için içeriden al. |
| 158 | `            return ((x + pay_x) / en, (y + pay_y) / boy, (x + w - pay_x) / en, (y + h - pay_y) / boy)` | Kağıdın içeriden alınmış yerini 0-1 oranları olarak döndürür. |
| 159 | `    return None` | Kağıt bulunamadığını bildirir. |
| 160 | `if A4_KUTUSU is None:` | Kullanıcı kağıdın yerini vermediyse otomatik ara. |
| 161 | `    A4_KUTUSU = beyaz_kagit_bul(goruntu, siniflar)` | Fotoğrafta beyaz kağıdı otomatik arar. |
| 162 | `    if A4_KUTUSU is not None:` | Kağıt bulunduysa aşağıdaki mesaj yazılır. |
| 163 | `        print(f"Fotoğrafta beyaz kağıt otomatik bulundu: {tuple(round(oran, 2) for oran in A4_KUTUSU)}")` | Ekrana bilgi / sonuç yazar. |
| 164 | `goruntu_duzeltilmis = goruntu` | Kağıt yoksa görüntü olduğu gibi kalır. |
| 165 | `isik_duzeltildi = A4_KUTUSU is not None` | Rapor için: düzeltme yapıldı mı?. |
| 166 | `if isik_duzeltildi:` | Beyaz referans varsa ışık düzeltmesi yapılır. |
| 167 | `    goruntu_duzeltilmis = isik_duzelt(goruntu, A4_KUTUSU)` | Fotoğrafa ışık düzeltmesini uygular. |
| 168 | `    print("Beyaz referansa göre ışık düzeltmesi yapıldı.")` | Ekrana bilgi / sonuç yazar. |
| 169 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 170 | `    print("Not: Beyaz referans yok (fotoğrafta beyaz kağıt bulunamadı); ışık düzeltmesi yapılmadı, sonuç ±1-2 seviye, karanlık fotoğrafta daha da fazla kayabilir.\nİpucu: Fotoğrafı, koyu veya renkli bir zeminin önünde tutulan beyaz bir A4 kağıtla çekersen ışık otomatik düzeltilir.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 5. Saç rengini ölç (Lab, medyan), seviyesini ve tonunu bul

| No | Kod | Açıklama |
|---|---|---|
| 171 | `SEVIYE_RGB = np.array([(12, 10, 10), (35, 25, 20), (60, 40, 28), (90, 60, 40), (120, 85, 55),` | 10 seviyenin referans RGB renklerini tanımlar (1-5. seviyeler bu satırda). |
| 172 | `                       (150, 110, 70), (175, 135, 85), (200, 160, 105), (220, 185, 125), (240, 215, 160)])` | Referans renklerin devamı (6-10. seviyeler). |
| 173 | `def lab_cevir(pikseller):` | RGB pikselleri Lab'a çeviren fonksiyonu tanımlar. |
| 174 | `    lab = cv2.cvtColor(pikseller.reshape(-1, 1, 3).astype(np.float32) / 255, cv2.COLOR_RGB2LAB)` | 0-1 ondalık giriş: L 0-100 aralığında çıkar. |
| 175 | `    return lab.reshape(-1, 3)` | Her satır bir pikselin (L, a, b) değeri. |
| 176 | `SEVIYE_LAB = lab_cevir(SEVIYE_RGB)` | Tablodaki 10 rengin Lab karşılığı. |
| 177 | `def rengi_olc(pikseller):` | Piksellerin tipik rengini ve seviyesini bulan fonksiyonu tanımlar. |
| 178 | `    lab_medyan = np.median(lab_cevir(pikseller), axis=0)` | Her kanalın ortanca değeri: parlama ve gölgeden az etkilenir. |
| 179 | `    seviye = np.argmin(np.abs(SEVIYE_LAB[:, 0] - lab_medyan[0])) + 1` | Açıklığı (L) en yakın tablo seviyesi. |
| 180 | `    return lab_medyan, seviye` | Tipik rengi (Lab) ve seviyeyi döndürür. |
| 181 | `def tonu_bul(lab, seviye):` | Bir rengin tonunu (siyah, doğal, küllü, altın, kızıl, gri, fantezi) bulan fonksiyonu tanımlar. |
| 182 | `    L, a, b = lab` | L açıklık, a yeşil-kırmızı, b mavi-sarı. |
| 183 | `    doygunluk = np.hypot(a, b)` | Rengin canlılığı (C): 0 = gri, büyüdükçe canlı. |
| 184 | `    renk_acisi = np.degrees(np.arctan2(b, a))` | Rengin yönü (h): ~45 kızıl, ~75 kahve/sarı, eksi = mavi/pembe. |
| 185 | `    referans_doygunluk = np.hypot(SEVIYE_LAB[seviye - 1, 1], SEVIYE_LAB[seviye - 1, 2])` | Aynı seviyedeki doğal saçın canlılığı. |
| 186 | `    if L < 20 and doygunluk < 12:` | Renk çok koyu ve neredeyse renksizse aşağıdaki satır çalışır. |
| 187 | `        return "siyah / çok koyu (ton ayırt edilemez)"` | Tonu "siyah / çok koyu (ton ayırt edilemez)" olarak döndürür. |
| 188 | `    if doygunluk < 8 and L >= 45:` | Renk renksiz ama açıksa aşağıdaki satır çalışır. |
| 189 | `        return "gri / beyaz (pigmentsiz)"` | Tonu "gri / beyaz (pigmentsiz)" olarak döndürür. |
| 190 | `    if doygunluk >= 20 and not (15 <= renk_acisi <= 100):` | Doğal saç renk açısı dışında, canlı bir renk. |
| 191 | `        if -45 <= renk_acisi < 15:` | Renk açısı pembe-mor aralığındaysa aşağıdaki satır çalışır. |
| 192 | `            return "fantezi: pembe / mor"` | Tonu "fantezi: pembe / mor" olarak döndürür. |
| 193 | `        if -135 <= renk_acisi < -45:` | Renk açısı mavi-mor aralığındaysa aşağıdaki satır çalışır. |
| 194 | `            return "fantezi: mavi / mor"` | Tonu "fantezi: mavi / mor" olarak döndürür. |
| 195 | `        return "fantezi: yeşil / turkuaz"` | Tonu "fantezi: yeşil / turkuaz" olarak döndürür. |
| 196 | `    if a >= 20 and renk_acisi <= 60:` | Kırmızı payı yüksek. |
| 197 | `        return "kızıl / bakır"` | Tonu "kızıl / bakır" olarak döndürür. |
| 198 | `    if doygunluk < 0.6 * referans_doygunluk:` | Aynı seviyedeki doğal saçtan belirgin soluk. |
| 199 | `        return "küllü / soğuk"` | Tonu "küllü / soğuk" olarak döndürür. |
| 200 | `    if doygunluk > 1.3 * referans_doygunluk:` | Aynı seviyedeki doğal saçtan belirgin canlı. |
| 201 | `        return "altın / sıcak"` | Tonu "altın / sıcak" olarak döndürür. |
| 202 | `    return "doğal"` | Tonu "doğal" olarak döndürür. |
| 203 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 204 | `    sac_pikselleri = goruntu_duzeltilmis[olcum_maskesi]` | Yalnızca saç maskesindeki pikseller. |
| 205 | `    sac_lab, sac_seviye = rengi_olc(sac_pikselleri)` | Saçın tipik rengini (Lab) ve seviyesini ölçer. |
| 206 | `    sac_tonu = tonu_bul(sac_lab, sac_seviye)` | Saçın tonunu bulur. |
| 207 | `    seviye_araligi = f"{sac_seviye}" if isik_duzeltildi else f"{sac_seviye} (beyaz referans yok: muhtemelen {max(1, sac_seviye - 1)}-{min(10, sac_seviye + 1)})"` | Beyaz referans yoksa ±1 aralık. |
| 208 | `    print(f"Saç seviyesi: {seviye_araligi}  (1 = siyah, 10 = açık sarı)")` | Ekrana bilgi / sonuç yazar. |
| 209 | `    print(f"Saç tonu: {sac_tonu}   (Lab: L = {sac_lab[0]:.1f}, a = {sac_lab[1]:.1f}, b = {sac_lab[2]:.1f})")` | Ekrana bilgi / sonuç yazar. |
| 210 | `    if sac_tonu.startswith("gri") or sac_tonu.startswith("fantezi"):` | Saç gri/beyaz veya fantezi renkse aşağıdaki not yazılır. |
| 211 | `        print("Not: Gri/beyaz ve fantezi renklerde 1-10 seviye ölçeği yalnızca yaklaşık açıklığı gösterir.")` | Ekrana bilgi / sonuç yazar. |
| 212 | `    piksel_satirlari = np.nonzero(olcum_maskesi)[0]` | Her saç pikselinin fotoğraftaki satır numarası. |
| 213 | `    piksel_acikligi = lab_cevir(sac_pikselleri)[:, 0]` | Her saç pikselinin açıklığı (L). |
| 214 | `    ust_sinir, alt_sinir = np.percentile(piksel_satirlari, [33, 67])` | Saçın üst ve alt üçte biri. |
| 215 | `    ust_alt_farki = np.median(piksel_acikligi[piksel_satirlari <= ust_sinir]) - np.median(piksel_acikligi[piksel_satirlari >= alt_sinir])` | Saçın üst üçte birinin açıklığından alt üçte birinin açıklığını çıkarır; büyükse ışık tepeden vuruyordur. |
| 216 | `    renksiz_orta_ton = 20 <= sac_lab[0] < 45 and np.hypot(sac_lab[1], sac_lab[2]) < 8` | Orta açıklıkta ama renksiz: doğal saçta olmaz (20 altı: doğal siyah-koyu kahve). |
| 217 | `    parlama_suphesi = renksiz_orta_ton or (ust_alt_farki > 8 and not sac_tonu.startswith("gri"))` | Ya da saçın üstü altından çok açık. |
| 218 | `    if parlama_suphesi:` | Parlama şüphesi varsa kullanıcıya uyarı yazılır / rapora uyarı satırı eklenir. |
| 219 | `        print("UYARI: Saçta tepeden gelen ışık parlaması olabilir; saç olduğundan açık ve gri görünüyor, seviye yüksek çıkmış olabilir.\nLütfen fotoğrafı daha düzenli çek: tepe lambasının hemen altında değil, önden gelen yumuşak ışıkta (ör. pencereye karşı), flaşsız ve saça doğrudan ışık vurmadan.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 220 | `    _, ust_seviye = rengi_olc(sac_pikselleri[piksel_satirlari <= ust_sinir])` | Saçın üst üçte biri (dibe yakın kısım). |
| 221 | `    _, alt_seviye = rengi_olc(sac_pikselleri[piksel_satirlari >= alt_sinir])` | Saçın alt üçte biri (uçlar). |
| 222 | `    renk_esit_degil = abs(int(ust_seviye) - int(alt_seviye)) >= 2 and not parlama_suphesi` | 2+ seviye fark: dip ve uçlar farklı renkte. |
| 223 | `    if renk_esit_degil:` | Saçın üstü ile uçları arasında 2+ seviye fark varsa not yazılır. |
| 224 | `        print(f"Not: Saçın üst kısmı {ust_seviye}. seviye, uçları {alt_seviye}. seviye; renk eşit dağılmamış (uzamış dip, ombre veya güneşte açılma olabilir). Yukarıdaki seviye tüm saçın ortancasıdır; boyamada dip ve uçlar ayrı ele alınabilir.")` | Ekrana bilgi / sonuç yazar. |
| 225 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 226 | `    print("Saç bulunamadığı için renk ölçülmedi.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 6. Hedef boya ile karşılaştırma ve olası sonuç

| No | Kod | Açıklama |
|---|---|---|
| 227 | `def boya_rengini_bul(yol):` | Hedef renk görselinden renk piksellerini çıkaran fonksiyonu tanımlar. |
| 228 | `    resim_bgr = resim_oku(yol)` | Görseli `resim_oku` ile okur (Türkçe karakterli yol desteği). |
| 229 | `    if resim_bgr is None:` | Görsel okunamadıysa aşağıdaki satır çalışır. |
| 230 | `        return None, "okunamadı"` | Görsel okunamadığı için piksel yerine None ve 'okunamadı' bilgisini döndürür. |
| 231 | `    resim = cv2.cvtColor(resim_bgr, cv2.COLOR_BGR2RGB)` | Görseli BGR'den RGB'ye çevirir. |
| 232 | `    olcum, _, siniflar_b, _ = sac_maskesi_bul(resim)` | Kutudaki modelin saçını aynı yöntemle bul. |
| 233 | `    if olcum.sum() >= MIN_SAC_PIKSELI:` | Görselde yeterli saç bulunduysa aşağıdaki satır çalışır. |
| 234 | `        return resim[olcum], "görseldeki modelin saçından"` | Görseldeki modelin saç piksellerini ve kaynağını döndürür. |
| 235 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 236 | `    orta = resim[boy // 4:3 * boy // 4, en // 4:3 * en // 4]` | Görselin ortadaki yarısı. |
| 237 | `    orta_sinif = siniflar_b[boy // 4:3 * boy // 4, en // 4:3 * en // 4]` | Görselin ortadaki yarısının piksel sınıflarını da keser. |
| 238 | `    orta = orta[(orta_sinif != 2) & (orta_sinif != 3) & (orta_sinif != 4)]` | Ten, yüz ve giysi pikselleri ölçülmesin. |
| 239 | `    renkli = orta[orta.min(axis=1) < 235]` | Beyaz (kağıt/fon) pikselleri at. |
| 240 | `    return (renkli if len(renkli) > 0 else orta), "görselin ortasındaki renkten"` | Hepsi beyazsa hepsini kullan. |
| 241 | `ALT_PIGMENT = {1: "kırmızı", 2: "kırmızı", 3: "kırmızı-turuncu", 4: "kızıl-turuncu", 5: "turuncu",` | Her seviyede saç açılırken ortaya çıkan doğal alt tonların sözlüğü (1-5. seviyeler). |
| 242 | `               6: "turuncu", 7: "turuncu-sarı", 8: "sarı-turuncu", 9: "sarı", 10: "açık sarı"}` | Saç açılırken ortaya çıkan doğal alt ton. |
| 243 | `def boyama_yorumu(sac_seviye, sac_tonu, hedef_seviye, hedef_tonu, onceden_boyali):` | Olası boyama sonucunu kurallarla açıklayan fonksiyonu tanımlar. |
| 244 | `    fark = hedef_seviye - sac_seviye` | Artı: açmak gerekiyor, eksi: koyulaştırma. |
| 245 | `    cumleler = []` | Açıklama cümlelerini toplamak için boş bir liste açar. |
| 246 | `    beklenen = hedef_seviye` | Başlangıçta beklenen seviyeyi hedef seviye kabul eder. |
| 247 | `    if hedef_tonu.startswith("fantezi") and sac_seviye < 8:` | Hedef fantezi renk ve saç 8. seviyeden koyuysa aşağıdaki satırlar çalışır. |
| 248 | `        beklenen = sac_seviye` | Saç açılamayacağı için beklenen seviye saçın kendi seviyesi olur. |
| 249 | `        cumleler.append("Fantezi renkler (pembe, mavi, yeşil...) koyu saçta görünmez; önce saçı yaklaşık 8-10. seviyeye açmak gerekir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 250 | `    elif fark <= 0:` | Hedef saçtan koyu veya aynıysa (koyulaştırma) aşağıdaki satırlar çalışır. |
| 251 | `        cumleler.append("Hedef renk saçından koyu veya aynı seviyede: koyulaştırma boyayla genellikle tek seferde olur.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 252 | `        if fark <= -3:` | 3 seviye veya daha fazla koyulaşma varsa ek uyarı eklenir. |
| 253 | `            cumleler.append("Çok fazla koyulaşma var: renk beklenenden koyu ve düz görünebilir; bir ara ton denemek daha güvenlidir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 254 | `    elif onceden_boyali:` | Açmak gerekiyor ve saç önceden boyalıysa aşağıdaki satırlar çalışır. |
| 255 | `        beklenen = sac_seviye` | Saç açılamayacağı için beklenen seviye saçın kendi seviyesi olur. |
| 256 | `        cumleler.append("Saç daha önce boyanmış: boya, eski boyayı açmaz. Önce renk açıcı / boya sökücü gerekir; yoksa saç yaklaşık bu seviyede kalır, yalnızca tonu değişir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 257 | `    elif fark <= 2:` | 1-2 seviye açmak gerekiyorsa aşağıdaki satır çalışır. |
| 258 | `        cumleler.append(f"Kalıcı boyalar genellikle 1-2 seviye açabilir: hedefe ({hedef_seviye}. seviye) yakın sonuç beklenir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 259 | `    elif fark <= 4:` | 3-4 seviye açmak gerekiyorsa aşağıdaki satırlar çalışır. |
| 260 | `        beklenen = sac_seviye + 3` | Yüksek açıcı boyayla en fazla yaklaşık 3 seviye açılabileceği varsayılır. |
| 261 | `        cumleler.append(f"{fark} seviye açmak gerekiyor: yüksek açıcı (high-lift) boya gerekir; tek seferde yaklaşık {beklenen}. seviyeye çıkılabilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 262 | `    else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 263 | `        beklenen = sac_seviye + 3` | Yüksek açıcı boyayla en fazla yaklaşık 3 seviye açılabileceği varsayılır. |
| 264 | `        cumleler.append(f"{fark} seviye açmak gerekiyor: boya tek başına bu farkı kapatamaz (yaklaşık en fazla 3 seviye açar). Önce saç açıcı (dekolorasyon) gerekir, birden fazla seans olabilir; profesyonel destek önerilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 265 | `    if beklenen > sac_seviye:` | Saç açılacaksa ortaya çıkacak alt ton açıklaması eklenir. |
| 266 | `        cumleler.append(f"Saç {beklenen}. seviyeye açılırken {ALT_PIGMENT[beklenen]} bir alt ton ortaya çıkar; hedef ton küllü/soğuksa bu sıcaklık görünebilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 267 | `    if sac_tonu.startswith("gri"):` | Saç gri/beyazsa ek öneri eklenir. |
| 268 | `        cumleler.append("Gri/beyaz saçta boyanın tutması için 'beyaz kapatma' özellikli boya önerilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 269 | `    cumleler.append("Bu bir tahmindir: gerçek sonuç boyanın markasına, oksidan oranına, bekleme süresine ve saçın yapısına bağlıdır.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 270 | `    return beklenen, cumleler` | Beklenen seviyeyi ve açıklama cümlelerini döndürür. |
| 271 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 272 | `    hedef_pikseller = np.array([BOYA_RENGI])` | Varsayılan: ayardaki RGB rengi. |
| 273 | `    hedef_kaynagi = "BOYA_RENGI ayarından"` | Hedef rengin nereden geldiğini (raporda göstermek için) yazar. |
| 274 | `    if BOYA_GORSELI is not None:` | Bir hedef renk görseli verildiyse aşağıdaki satırlar çalışır. |
| 275 | `        pikseller, nereden = boya_rengini_bul(BOYA_GORSELI)` | Görselden hedef renk piksellerini ve nereden alındığını bulur. |
| 276 | `        if pikseller is None:` | Görsel okunamadıysa aşağıdaki uyarı verilir. |
| 277 | `            print(f"UYARI: '{BOYA_GORSELI}' okunamadı; BOYA_RENGI kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 278 | `        else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 279 | `            hedef_pikseller = pikseller` | Hedef renk olarak görselden çıkan pikselleri kullanır. |
| 280 | `            hedef_kaynagi = f"'{BOYA_GORSELI}' görselinden, {nereden}"` | Hedef rengin kaynağını görsel adıyla birlikte yazar. |
| 281 | `    hedef_lab, hedef_seviye = rengi_olc(hedef_pikseller)` | Hedef rengin Lab değerini ve seviyesini ölçer. |
| 282 | `    hedef_tonu = tonu_bul(hedef_lab, hedef_seviye)` | Hedef rengin tonunu bulur. |
| 283 | `    seviye_farki = hedef_seviye - sac_seviye` | Artı ise hedef daha açık. |
| 284 | `    delta_e = np.linalg.norm(hedef_lab - sac_lab)` | ΔE: Lab'da iki renk arası uzaklık. |
| 285 | `    print(f"Hedef renk ({hedef_kaynagi}): seviye {hedef_seviye}, ton: {hedef_tonu}")` | Ekrana bilgi / sonuç yazar. |
| 286 | `    print(f"Fark: {seviye_farki:+d} seviye, ΔE = {delta_e:.1f}")` | Ekrana bilgi / sonuç yazar. |
| 287 | `    yon = "daha açık" if seviye_farki > 0 else "daha koyu"` | Fark pozitifse hedef daha açık. |
| 288 | `    print(f"Hedef renk, saçından {abs(seviye_farki)} seviye {yon}." if seviye_farki != 0 else "Hedef renk ile saç aynı seviyede.")` | Ekrana bilgi / sonuç yazar. |
| 289 | `    beklenen_seviye, cumleler = boyama_yorumu(sac_seviye, sac_tonu, hedef_seviye, hedef_tonu, ONCEDEN_BOYALI)` | Olası sonucu kurallarla hesaplar: beklenen seviye ve açıklamalar. |
| 290 | `    print(f"\nOlası sonuç: yaklaşık {beklenen_seviye}. seviye")` | Ekrana bilgi / sonuç yazar. |
| 291 | `    for cumle in cumleler:` | Açıklama cümlelerini sırayla dolaşır. |
| 292 | `        print(" -", cumle)` | Ekrana bilgi / sonuç yazar. |
| 293 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 294 | `    print("Saç bulunamadığı için boya karşılaştırması yapılmadı.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 7. Renk önizlemesi: YALNIZCA saçın rengi değişir (yüz, kaş, göz, ten, giysi aynı kalır; saçın dokusu korunur). Görsel 8. hücredeki raporda gösterilir

| No | Kod | Açıklama |
|---|---|---|
| 295 | `def saci_boya(resim, maske, siniflar, kaynak_lab, hedef_lab):` | Yalnızca saçın rengini değiştiren önizleme fonksiyonunu tanımlar. |
| 296 | `    lab = cv2.cvtColor(resim.astype(np.float32) / 255, cv2.COLOR_RGB2LAB)` | Fotoğrafı Lab'a çevir (L 0-100). |
| 297 | `    olcek = np.clip((hedef_lab[0] + 10) / (kaynak_lab[0] + 10), 0.5, 3.0)` | Koyu saç açılırken doku (açık-koyu farkları) da biraz büyür. |
| 298 | `    kalinlik = max(2, min(resim.shape[:2]) // 150)` | Saç kenarından içe doğru geçiş bandının kalınlığı (piksel). |
| 299 | `    degismez = (siniflar >= 2) \| ((siniflar == 0) & ~olcum_maskesi & (np.abs(lab[:, :, 0] - kaynak_lab[0]) > 30))` | Yüz, ten, giysi ve saça benzemeyen arka plan kesinlikle değişmez. |
| 300 | `    icerlik = np.clip(cv2.distanceTransform((maske & ~degismez).astype(np.uint8), cv2.DIST_L2, 3) / kalinlik, 0, 1)` | Kenarda 0, saçın içinde 1. |
| 301 | `    yeni = lab.copy()` | Yeni renkleri yazmak için Lab görüntünün bir kopyasını alır. |
| 302 | `    yeni[:, :, 0] = np.clip(hedef_lab[0] + (lab[:, :, 0] - kaynak_lab[0]) * olcek * icerlik, 0, 100)` | Açıklık: hedefe taşı, dokuyu yalnızca saçın içinde koru (kenarda parlama hâlesi olmasın). |
| 303 | `    yeni[:, :, 1:] = hedef_lab[1:] + (lab[:, :, 1:] - kaynak_lab[1:]) * icerlik[:, :, np.newaxis]` | Renk (a, b): aynı şekilde. |
| 304 | `    yeni_rgb = np.clip(cv2.cvtColor(yeni, cv2.COLOR_LAB2RGB), 0, 1)` | Yeni Lab görüntüyü RGB'ye çevirir ve 0-1 aralığına sıkıştırır. |
| 305 | `    genis = cv2.dilate(maske.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=max(1, min(resim.shape[:2]) // 300))` | Maskeyi hafif genişlet: kenardaki eski renkli tel kalıntıları da boyansın. |
| 306 | `    yumusatma = max(1.0, min(resim.shape[:2]) / 500)` | Kenar yumuşatma miktarı, fotoğraf boyutuna göre. |
| 307 | `    agirlik = cv2.GaussianBlur(genis.astype(np.float32), (0, 0), yumusatma)[:, :, np.newaxis]` | Saçta 1, dışında 0, kenarda yumuşak geçiş. |
| 308 | `    agirlik[degismez] = 0` | Değişmeyecek piksellerin boya ağırlığını sıfırlar. |
| 309 | `    sonuc = resim / 255 * (1 - agirlik) + yeni_rgb * agirlik` | Saçta yeni renk, dışında orijinal. |
| 310 | `    return (sonuc * 255).round().astype(np.uint8)` | Sonucu 0-255 tam sayı görüntü olarak döndürür. |
| 311 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 312 | `    kaynak_lab, _ = rengi_olc(goruntu[olcum_maskesi])` | Fotoğraftaki (ışığı düzeltilmemiş) saç rengi. |
| 313 | `    if beklenen_seviye == hedef_seviye:` | Hedefe ulaşılabiliyorsa aşağıdaki satır çalışır. |
| 314 | `        olasi_lab = hedef_lab` | Hedefe ulaşılabilir. |
| 315 | `    elif beklenen_seviye == sac_seviye:` | Saç açılamıyorsa aşağıdaki satır çalışır. |
| 316 | `        olasi_lab = np.array([sac_lab[0], hedef_lab[1], hedef_lab[2]])` | Açılamaz: açıklık aynı, yalnızca ton değişir. |
| 317 | `    else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 318 | `        olasi_lab = SEVIYE_LAB[beklenen_seviye - 1]` | Kısmen açılır: beklenen seviyenin doğal (sıcak) rengi. |
| 319 | `    olasi = saci_boya(goruntu, sac_maskesi, siniflar, kaynak_lab, olasi_lab)` | Saçı olası sonuca boyanmış önizlemeyi üretir. |
| 320 | `    for sinif_no, sinif_adi in [(3, "yüz derisi (kaş, göz dahil)"), (4, "giysi")]:` | Yüz derisi ve giysi sınıfları için sırayla kontrol yapar. |
| 321 | `        degisen = np.sum(np.any(olasi != goruntu, axis=2) & (siniflar == sinif_no))` | Önizlemede rengi değişen piksel sayısı. |
| 322 | `        print(f"Önizlemede rengi değişen {sinif_adi} pikseli: {degisen}")` | Ekrana bilgi / sonuç yazar. |
| 323 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 324 | `    print("Saç bulunamadığı için önizleme yapılmadı.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 8. Analiz raporu: yüklenen fotoğraf ile program çıktısı yan yana, analizler altta (ayrıca PNG olarak kaydedilir)

| No | Kod | Açıklama |
|---|---|---|
| 325 | `def lab_rgb(lab):` | Tek bir Lab rengini ekranda gösterilebilir RGB'ye çeviren fonksiyonu tanımlar. |
| 326 | `    return np.clip(cv2.cvtColor(np.array([[lab]], dtype=np.float32), cv2.COLOR_LAB2RGB)[0, 0], 0, 1)` | Tek bir Lab rengini 0-1 RGB'ye çevir (renk kareleri için). |
| 327 | `satirlar = []` | Raporun alt kısmındaki yazılar. |
| 328 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 329 | `    satirlar.append(f"SAÇ: seviye {seviye_araligi}   \|   ton: {sac_tonu}")` | Raporun yazı kısmına bu satırı ekler. |
| 330 | `    satirlar.append(f"Saç bölgesi: fotoğrafın %{100 * olcum_maskesi.mean():.1f}'i   \|   ölçüme giren yüz pikseli: {np.sum(olcum_maskesi & (siniflar == 3))}, giysi pikseli: {np.sum(olcum_maskesi & (siniflar == 4))}")` | Raporun yazı kısmına bu satırı ekler. |
| 331 | `    satirlar.append(f"Işık düzeltmesi: {'yapıldı (beyaz referans)' if isik_duzeltildi else 'yapılmadı (beyaz referans yok)'}   \|   kişi sayısı: {max(kisi_sayisi, 1)}")` | Raporun yazı kısmına bu satırı ekler. |
| 332 | `    if parlama_suphesi:` | Parlama şüphesi varsa kullanıcıya uyarı yazılır / rapora uyarı satırı eklenir. |
| 333 | `        satirlar.append("UYARI: Tepeden ışık parlaması olabilir; seviye yüksek çıkmış olabilir. Fotoğrafı önden gelen yumuşak ışıkta tekrar çek.")` | Raporun yazı kısmına bu satırı ekler. |
| 334 | `    if renk_esit_degil:` | Saçın üstü ile uçları arasında 2+ seviye fark varsa not yazılır. |
| 335 | `        satirlar.append(f"Not: Renk eşit değil: üst kısım {ust_seviye}. seviye, uçlar {alt_seviye}. seviye (dip/uç farkı, ombre veya güneş açması).")` | Raporun yazı kısmına bu satırı ekler. |
| 336 | `    satirlar.append(f"HEDEF: seviye {hedef_seviye}, ton: {hedef_tonu}  ({hedef_kaynagi})")` | Raporun yazı kısmına bu satırı ekler. |
| 337 | `    satirlar.append(f"FARK: {seviye_farki:+d} seviye, ΔE = {delta_e:.1f}")` | Raporun yazı kısmına bu satırı ekler. |
| 338 | `    satirlar.append(f"OLASI SONUÇ: yaklaşık {beklenen_seviye}. seviye")` | Raporun yazı kısmına bu satırı ekler. |
| 339 | `    for cumle in cumleler:` | Açıklama cümlelerini sırayla dolaşır. |
| 340 | `        satirlar.extend(textwrap.wrap("- " + cumle, 95))` | Uzun cümleyi 95 karakterlik satırlara böl. |
| 341 | `    cikti_resmi = olasi` | Sağdaki görsel: olası sonuç önizlemesi. |
| 342 | `    cikti_basligi = f"Program çıktısı: olası sonuç (~{beklenen_seviye}. seviye)"` | Sağdaki görselin başlığını yazar. |
| 343 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 344 | `    satirlar.append("SONUÇ: Fotoğrafta saç bulunamadı; analiz yapılamadı.")` | Raporun yazı kısmına bu satırı ekler. |
| 345 | `    cikti_resmi = kanit` | Saç yoksa sağda bölütleme kanıtı gösterilir. |
| 346 | `    cikti_basligi = "Program çıktısı: bölütleme (saç bulunamadı)"` | Saç bulunamadığında sağdaki görselin başlığını yazar. |
| 347 | `fig = plt.figure(figsize=(14, 10))` | Rapor için 14×10 inç büyüklüğünde bir çizim alanı açar. |
| 348 | `ust_sol = fig.add_axes([0.02, 0.42, 0.47, 0.48])` | [sol, alt, genişlik, yükseklik] (0-1 oran). |
| 349 | `ust_sag = fig.add_axes([0.51, 0.42, 0.47, 0.48])` | Sağ üstte ikinci görsel için alan açar. |
| 350 | `alt = fig.add_axes([0.02, 0.0, 0.96, 0.40])` | Altta renk kareleri ve yazılar için geniş bir alan açar. |
| 351 | `ust_sol.imshow(goruntu)` | Sol üste yüklenen fotoğrafı çizer. |
| 352 | `ust_sol.set_title("Yüklenen fotoğraf")` | Sol görselin başlığını yazar. |
| 353 | `ust_sag.imshow(cikti_resmi)` | Sağ üste program çıktısını çizer. |
| 354 | `ust_sag.set_title(cikti_basligi)` | Sağ görselin başlığını yazar. |
| 355 | `for eksen in (ust_sol, ust_sag, alt):` | Üç alanı sırayla dolaşır. |
| 356 | `    eksen.axis("off")` | Alanın eksen çizgilerini ve sayılarını gizler. |
| 357 | `alt.set_xlim(0, 1)` | Alt alanın yatay ölçeğini 0-1 yapar (konumlar oranla verilsin diye). |
| 358 | `alt.set_ylim(0, 1)` | Alt alanın dikey ölçeğini 0-1 yapar. |
| 359 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 360 | `    for sira, (lab, etiket) in enumerate([(sac_lab, "Şu anki saç"), (hedef_lab, "Hedef renk"), (olasi_lab, "Olası sonuç")]):` | Üç rengi (şu anki, hedef, olası) adlarıyla sırayla dolaşır. |
| 361 | `        alt.add_patch(Rectangle((0.01 + 0.12 * sira, 0.65), 0.10, 0.28, color=lab_rgb(lab)))` | Solda renk karesi. |
| 362 | `        alt.text(0.06 + 0.12 * sira, 0.61, etiket, ha="center", va="top", fontsize=9)` | Karenin altına adı. |
| 363 | `for sira, satir in enumerate(satirlar):` | Raporun yazı satırlarını sırayla dolaşır. |
| 364 | `    alt.text(0.38, 0.95 - 0.07 * sira, satir, fontsize=10, va="top")` | Sağda yazılar, alt alta. |
| 365 | `fig.suptitle("Saç Rengi Ölçer - Analiz Raporu (önizleme yaklaşıktır, gerçek boyama sonucu değildir)", fontsize=13)` | Bütün çizimin üst başlığını yazar. |
| 366 | `os.makedirs("ciktilar", exist_ok=True)` | Rapor klasörü yoksa oluştur. |
| 367 | `rapor_yolu = "ciktilar/" + FOTOGRAF.replace("\\", "/").split("/")[-1].rsplit(".", 1)[0] + "_analiz.png"` | Fotoğrafın adından (uzantısız) rapor dosyasının yolunu oluşturur: ciktilar/<ad>_analiz.png. |
| 368 | `fig.savefig(rapor_yolu, dpi=120, bbox_inches="tight")` | Raporu PNG olarak kaydet. |
| 369 | `plt.show()` | Çizimi ekranda gösterir. |
| 370 | `print(f"Rapor kaydedildi: {rapor_yolu}")` | Ekrana bilgi / sonuç yazar. |

## Hücre 9. Sentetik test (fotoğraf gerekmez)

| No | Kod | Açıklama |
|---|---|---|
| 371 | `TEST_A4 = (0.75, 0.0, 1.0, 0.25)` | Test görüntüsünde kağıdın yeri (sağ üst). |
| 372 | `ISIKLAR = {"normal": (1.0, 1.0, 1.0), "sarı": (1.0, 0.9, 0.7), "mavi": (0.75, 0.9, 1.0), "loş": (0.5, 0.5, 0.5)}` | Test edilecek 4 ışığın R, G, B çarpanlarını tanımlar. |
| 373 | `for isik_adi, kazanc in ISIKLAR.items():` | Her ışığı adı ve çarpanlarıyla sırayla dolaşır. |
| 374 | `    dogru = np.array([0, 0])` | Doğru bulunan renk sayısı: [düzeltme kapalı, açık]. |
| 375 | `    for i in range(10):` | 10 seviye rengini sırayla dener (i: 0-9). |
| 376 | `        test = np.full((40, 40, 3), SEVIYE_RGB[i], dtype=np.float32)` | Düz saç rengi (gerçek seviye: i + 1). |
| 377 | `        test[0:10, 30:40] = 255` | Sağ üst köşeye beyaz kağıt. |
| 378 | `        bozuk = np.clip(test * kazanc, 0, 255).astype(np.uint8)` | Işık bozulması. |
| 379 | `        duzeltilmis = isik_duzelt(bozuk, TEST_A4)` | Bozuk görüntüye köşedeki kağıda göre ışık düzeltmesi uygular. |
| 380 | `        lab_kapali, seviye_kapali = rengi_olc(bozuk[10:, 0:30])` | Kağıt olmayan bölge = saç. |
| 381 | `        lab_acik, seviye_acik = rengi_olc(duzeltilmis[10:, 0:30])` | Düzeltilmiş görüntüdeki saç bölgesini ölçer. |
| 382 | `        dogru += [seviye_kapali == i + 1, seviye_acik == i + 1]` | Doğru bulunduysa 1 ekle (True = 1). |
| 383 | `    print(f"{isik_adi:6} ışık \| doğru seviye: düzeltme kapalı {dogru[0]}/10, açık {dogru[1]}/10")` | Ekrana bilgi / sonuç yazar. |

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
