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
| 6 | `try:` | Mediapipe kurulu değilse program durmasın. |
| 7 | `    import mediapipe as mp` | Google'ın hazır görüntü modelleri (saç bölütleme için). |
| 8 | `    from mediapipe.tasks import python as mp_gorev` | MediaPipe'ın model ayarları (BaseOptions) bölümünü `mp_gorev` adıyla içe aktarır. |
| 9 | `    from mediapipe.tasks.python import vision` | MediaPipe'ın görüntü modelleri (bölütleyici) bölümünü içe aktarır. |
| 10 | `    MEDIAPIPE_VAR = True` | mediapipe başarıyla yüklendi diye işaretler. |
| 11 | `except ImportError:` | mediapipe kurulu değilse (içe aktarma hatası) aşağıdaki satırlar çalışır; program durmaz. |
| 12 | `    MEDIAPIPE_VAR = False` | mediapipe olmadığını işaretler; saç otomatik bulunamayacak. |
| 13 | `    print("UYARI: 'mediapipe' paketi kurulu değil; saç otomatik bulunamayacak. Kurmak için: pip install mediapipe  (kurmadan devam edersen SAC_KUTUSU ile saç bölgesini elle verebilirsin)")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 14 | `FOTOGRAF = "fotograflar/foto.jpg"` | Analiz edilecek fotoğraf: "fotograflar" klasörüne koyup adını buraya yaz (selfie, portre veya saç fotoğrafı). |
| 15 | `A4_KUTUSU = None` | Fotoğrafta beyaz kağıt / beyaz duvar varsa yeri: (sol, üst, sağ, alt), 0-1 oran; yoksa None. |
| 16 | `SAC_KUTUSU = None` | Model saç bulamazsa elle verilecek saç bölgesi (aynı biçimde); None ise analiz durur. |
| 17 | `BOYA_RENGI = "karamel"` | Hedef renk: aşağıdaki RENK_ADLARI'ndan bir ad (ör. "yeşil") veya RGB sayıları (ör. (180, 120, 60)); BOYA_GORSELI verilirse kullanılmaz. |
| 18 | `BOYA_GORSELI = None` | Hedef renk için görsel: boya kutusu / renk kartelası / modelin fotoğrafı, ör. "fotograflar/boya.jpg". |
| 19 | `ONCEDEN_BOYALI = False` | Saç daha önce boyandıysa True (boya, eski boyayı açmaz). |
| 20 | `MODEL = "modeller/selfie_multiclass_256x256.tflite"` | Saç / yüz / giysi / arka planı ayıran hazır model. |
| 21 | `MIN_SAC_PIKSELI = 500` | Ölçülecek saç pikseli bundan azsa "saç bulunamadı". |
| 22 | `ORNEK_FOTOGRAF = "ornek/ornek_sac.png"` | Fotoğraf okunamazsa kullanılan örnek (sentetik, insan yok). |
| 23 | `ORNEK_SAC_KUTUSU = (0.30, 0.25, 0.70, 0.75)` | Örnek görüntüdeki saçın yeri. |
| 24 | `ORNEK_A4_KUTUSU = (0.80, 0.05, 0.95, 0.25)` | Örnek görüntüdeki beyaz kağıdın yeri. |
| 25 | `RENK_ADLARI = {` | BOYA_RENGI'ne yazılabilecek adlar ve yaklaşık RGB değerleri (marka standardı değil). |
| 26 | `    "siyah": (25, 20, 20), "koyu kahve": (55, 35, 25), "kahve": (95, 60, 40), "açık kahve": (140, 95, 60),` | Koyu tonlar. |
| 27 | `    "karamel": (180, 120, 60), "koyu sarı": (190, 150, 95), "sarı": (220, 185, 120), "açık sarı": (235, 210, 150),` | Açık tonlar. |
| 28 | `    "küllü sarı": (200, 190, 170), "platin": (230, 225, 210), "gri": (160, 160, 160), "beyaz": (235, 235, 235),` | Küllü / gri. |
| 29 | `    "bakır": (185, 95, 45), "kızıl": (160, 50, 30), "bordo": (100, 20, 35), "turuncu": (230, 120, 40), "lila": (200, 170, 225), "açık pembe": (245, 180, 205),` | Kızıl tonlar, lila ve açık pembe. |
| 30 | `    "mor": (120, 40, 140), "pembe": (230, 110, 160), "mavi": (40, 80, 180), "yeşil": (40, 140, 70), "açık mavi": (140, 190, 235), "koyu mavi": (25, 40, 100), "açık yeşil": (160, 220, 170), "koyu yeşil": (20, 75, 40)}` | Fantezi renkler. |

## Hücre 2. Fotoğrafı yükle

| No | Kod | Açıklama |
|---|---|---|
| 31 | `def kutu_gecerli_mi(kutu):` | Bir oran kutusunun geçerli olup olmadığını kontrol eden fonksiyonu tanımlar. |
| 32 | `    sol, ust, sag, alt = kutu` | Kutudaki 4 oranı (sol, üst, sağ, alt) ayrı değişkenlere açar. |
| 33 | `    return 0 <= sol < sag <= 1 and 0 <= ust < alt <= 1` | Oranlar 0-1 arasında, sol < sağ, üst < alt. |
| 34 | `def resim_oku(yol):` | `cv2.imread` Türkçe karakterli yolu (ç, ş, ğ, ı...) okuyamaz; dosyayı bayt olarak okuyup çözeriz. |
| 35 | `    try:` | Aşağıdaki satırları dener; hata olursa except kısmına geçer. |
| 36 | `        veri = np.fromfile(yol, dtype=np.uint8)` | Dosyayı bayt dizisi olarak okur (Türkçe karakterli yollarda da çalışır). |
| 37 | `    except OSError:` | Dosya yok / klasör / erişilemiyor. |
| 38 | `        return None` | Okunamadığını bildirir (None). |
| 39 | `    return cv2.imdecode(veri, cv2.IMREAD_COLOR) if veri.size > 0 else None` | Boş dosya ya da bozuk/desteklenmeyen biçim: None. |
| 40 | `goruntu_bgr = resim_oku(FOTOGRAF)` | OpenCV fotoğrafı BGR sırasıyla okur; okuyamazsa None döner. |
| 41 | `if goruntu_bgr is None:` | Fotoğraf okunamadıysa (dosya yok veya bozuk) aşağıdaki satırlar çalışır. |
| 42 | `    if os.path.isfile(FOTOGRAF):` | Dosya var ama okunamıyor. |
| 43 | `        print(f"UYARI: '{FOTOGRAF}' okunamadı (bozuk veya desteklenmeyen biçim). Örnek görüntü kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 44 | `    else:` | Dosya yok: henüz fotoğraf eklenmemiş. |
| 45 | `        print(f"Not: '{FOTOGRAF}' bulunamadı. Kendi fotoğrafını 'fotograflar' klasörüne koyup adını 1. hücredeki FOTOGRAF satırına yaz. Şimdilik örnek görüntü gösteriliyor.")` | Ekrana bilgi / sonuç yazar. |
| 46 | `    FOTOGRAF = ORNEK_FOTOGRAF` | Fotoğraf yolunu örnek görüntüyle değiştirir. |
| 47 | `    goruntu_bgr = resim_oku(FOTOGRAF)` | Fotoğrafı `resim_oku` ile okur. |
| 48 | `TR_HARF = str.maketrans("ÇĞIİÖŞÜçğıöşü", "CGIIOSUcgiosu")` | "Yeşil", "YESIL", "yesil" aynı sayılsın diye Türkçe harfleri sadeleştirir. |
| 49 | `if isinstance(BOYA_RENGI, str):` | Renk adıyla yazıldıysa tablodan RGB değerini bul. |
| 50 | `    sade_adlar = {ad.translate(TR_HARF).lower(): rgb for ad, rgb in RENK_ADLARI.items()}` | Tablodaki adların sade (Türkçe harfsiz, küçük harfli) hâlleriyle bir arama sözlüğü kurar. |
| 51 | `    BOYA_RENGI = sade_adlar.get(" ".join(BOYA_RENGI.translate(TR_HARF).lower().split()), BOYA_RENGI)` | Bulunamazsa yazı olarak kalır, aşağıda uyarı verilir. |
| 52 | `renk_dogru = isinstance(BOYA_RENGI, (tuple, list)) and len(BOYA_RENGI) == 3 and all(isinstance(d, (int, float)) and 0 <= d <= 255 for d in BOYA_RENGI)` | 0-255 arası üç sayı mı?. |
| 53 | `if not renk_dogru:` | Renk geçersizse uyarı verilecek. |
| 54 | `    print(f"UYARI: BOYA_RENGI = {BOYA_RENGI!r} geçersiz. Şu adlardan biri ya da 0-255 arası üç sayı olmalı: {', '.join(RENK_ADLARI)}. Varsayılan renk (karamel) kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 55 | `    BOYA_RENGI = (180, 120, 60)` | Geçersiz renk yerine varsayılan karamel rengi (180, 120, 60) kullanılır. |
| 56 | `if FOTOGRAF == ORNEK_FOTOGRAF:` | Örnek görüntüde insan yok: saç ve kağıt için hazır kutuları kullan. |
| 57 | `    SAC_KUTUSU = ORNEK_SAC_KUTUSU` | Örnek görüntüdeki saçın hazır kutusunu kullanır. |
| 58 | `    A4_KUTUSU = ORNEK_A4_KUTUSU` | Örnek görüntüdeki beyaz kağıdın hazır kutusunu kullanır. |
| 59 | `goruntu = cv2.cvtColor(goruntu_bgr, cv2.COLOR_BGR2RGB)` | Ekranda doğru renk için RGB'ye çevir. |
| 60 | `yukseklik, genislik = goruntu.shape[:2]` | Görüntünün piksel cinsinden yüksekliğini ve genişliğini alır. |
| 61 | `print(f"Fotoğraf: {FOTOGRAF}  ({genislik} x {yukseklik} piksel)")` | Ekrana bilgi / sonuç yazar. |
| 62 | `if np.array_equal(goruntu[:, :, 0], goruntu[:, :, 1]) and np.array_equal(goruntu[:, :, 1], goruntu[:, :, 2]):` | Üç kanal aynıysa fotoğraf siyah-beyazdır. |
| 63 | `    print("UYARI: Fotoğraf siyah-beyaz; saçın tonu ölçülemez, seviye yalnızca açıklığa göre yaklaşık bulunur.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 64 | `if A4_KUTUSU is not None and not kutu_gecerli_mi(A4_KUTUSU):` | Bir A4 kutusu verilmiş ama geçersizse aşağıdaki satırlar çalışır. |
| 65 | `    print("UYARI: A4_KUTUSU geçersiz (0-1 arası olmalı, sol < sağ, üst < alt). Işık düzeltmesi yapılmayacak.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 66 | `    A4_KUTUSU = None` | Kağıdı yok sayar; ışık düzeltmesi yapılmaz. |

## Hücre 3. Saç maskesi: fotoğrafta YALNIZCA saç piksellerini bul (kaş, göz, ten, sakal, giysi, arka plan hariç)

| No | Kod | Açıklama |
|---|---|---|
| 67 | `bolutleyici = None` | Model kullanılamazsa None kalır. |
| 68 | `if MEDIAPIPE_VAR and os.path.isfile(MODEL):` | mediapipe kuruluysa ve model dosyası varsa modeli yükler. |
| 69 | `    temel_ayar = mp_gorev.BaseOptions(model_asset_buffer=open(MODEL, "rb").read())` | Modelin temel ayarını oluşturur; modeli bayt olarak okur (Türkçe karakterli yollarda da çalışır). |
| 70 | `    secenekler = vision.ImageSegmenterOptions(base_options=temel_ayar, output_category_mask=True, output_confidence_masks=True)` | Modelden hem piksel sınıflarını hem de saç olasılıklarını ister. |
| 71 | `    bolutleyici = vision.ImageSegmenter.create_from_options(secenekler)` | Model bir kez yüklenir, her fotoğrafta kullanılır. |
| 72 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 73 | `    print(f"UYARI: Saç bölütleme modeli kullanılamıyor (mediapipe kurulu değil veya '{MODEL}' bulunamadı). Saç yalnızca elle verilen SAC_KUTUSU ile ölçülebilir.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 74 | `def sac_maskesi_bul(resim):` | Bir fotoğraftaki saç maskesini bulan fonksiyonu tanımlar. |
| 75 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 76 | `    if bolutleyici is None:` | Model yoksa: hiç saç bulunamadı say (her piksel "arka plan"). |
| 77 | `        bos = np.zeros((boy, en), dtype=bool)` | Fotoğrafla aynı boyutta, hiç saç içermeyen (tamamen False) bir maske oluşturur. |
| 78 | `        return bos, bos, np.zeros((boy, en), dtype=np.uint8), 0` | Model yokken: boş ölçüm ve saç maskesi, hepsi 'arka plan' olan sınıflar ve 0 kişi döndürür. |
| 79 | `    sonuc = bolutleyici.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(resim)))` | Görüntüyü MediaPipe biçimine çevirip modele verir; model her pikseli sınıflandırır. |
| 80 | `    siniflar = np.squeeze(sonuc.category_mask.numpy_view())` | Her piksel: 0 arka plan, 1 saç, 2 vücut derisi, 3 yüz derisi, 4 giysi, 5 diğer. |
| 81 | `    sac = ((np.squeeze(sonuc.confidence_masks[1].numpy_view()) > 0.15) & (siniflar < 2)).astype(np.uint8)` | Saç olasılığı %15'ten yüksek pikseller (ince uçlar da gelsin); ten, yüz ve giysi hariç. |
| 82 | `    cekirdek = max(3, min(boy, en) // 100)` | Temizleme boyutu fotoğrafın boyutuna göre (kısa kenarın %1'i). |
| 83 | `    sac = cv2.morphologyEx(sac, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))` | Açma: küçük gürültü noktalarını sil (küçük çekirdek ince uçları korur). |
| 84 | `    _, yuz_etiketleri, yuz_bilgi, _ = cv2.connectedComponentsWithStats((siniflar == 3).astype(np.uint8))` | Yüz derisi parçaları. |
| 85 | `    yuz_alanlari = yuz_bilgi[1:, cv2.CC_STAT_AREA]` | 0. parça arka plan; geri kalanlar yüz parçaları. |
| 86 | `    kisi_sayisi = int(np.sum((yuz_alanlari > 0.1 * yuz_alanlari.max(initial=0)) & (yuz_alanlari > 0.002 * siniflar.size)))` | En büyük yüzün %10'undan ve fotoğrafın %0.2'sinden büyük parçalar = kişi. |
| 87 | `    if kisi_sayisi > 1:` | Fotoğrafta birden fazla kişi varsa aşağıdaki satırlar çalışır. |
| 88 | `        ana_yuz_cevresi = cv2.dilate((yuz_etiketleri == np.argmax(yuz_alanlari) + 1).astype(np.uint8), np.ones((10 * cekirdek, 10 * cekirdek), np.uint8))` | En büyük yüz = ana kişi; saç çizgisine değsin diye biraz büyüt. |
| 89 | `        _, sac_etiketleri = cv2.connectedComponents(sac)` | Saç maskesini birbirinden ayrı parçalara böl. |
| 90 | `        degen_parcalar = np.unique(sac_etiketleri[(ana_yuz_cevresi > 0) & (sac > 0)])` | Ana yüze değen saç parçaları. |
| 91 | `        sac = np.isin(sac_etiketleri, degen_parcalar[degen_parcalar > 0]).astype(np.uint8)` | Yalnızca onları tut. |
| 92 | `    olcum = cv2.erode(sac & (siniflar == 1), np.ones((3 * cekirdek, 3 * cekirdek), np.uint8)) > 0` | Ölçüm: yalnızca kesin saç pikselleri, kenarı aşındırılmış (arka planla karışan tel uçları ölçülmesin). |
| 93 | `    return olcum, sac > 0, siniflar, kisi_sayisi` | Ölçüm maskesini, saç maskesini, piksel sınıflarını ve kişi sayısını döndürür. |
| 94 | `olcum_maskesi, sac_maskesi, siniflar, kisi_sayisi = sac_maskesi_bul(goruntu)` | Fonksiyonu yüklenen fotoğrafa uygular ve dört sonucu değişkenlere alır. |
| 95 | `if kisi_sayisi > 1:` | Fotoğrafta birden fazla kişi varsa aşağıdaki satırlar çalışır. |
| 96 | `    print(f"UYARI: Fotoğrafta {kisi_sayisi} kişi var; yalnızca en büyük yüzün (ana kişinin) saçı ölçülecek.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 97 | `model_buldu = olcum_maskesi.sum() >= MIN_SAC_PIKSELI` | Model yeterli saç buldu mu?. |
| 98 | `analiz_var = model_buldu or (SAC_KUTUSU is not None and kutu_gecerli_mi(SAC_KUTUSU))` | Analiz için ya model saç bulmalı ya da elle geçerli bir kutu verilmeli. |
| 99 | `if model_buldu:` | Model yeterli saç bulduysa aşağıdaki satırlar çalışır. |
| 100 | `    print(f"Saç bulundu: fotoğrafın %{100 * olcum_maskesi.mean():.1f}'i ölçülecek.")` | Ekrana bilgi / sonuç yazar. |
| 101 | `    if olcum_maskesi.mean() < 0.005:` | Saç fotoğrafın %0.5'inden azsa. |
| 102 | `        print("UYARI: Görünen saç çok az; sonuç güvenilir olmayabilir. Saçın daha çok göründüğü bir fotoğraf dene.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 103 | `elif analiz_var:` | Model saç bulamadı ama elle geçerli bir saç kutusu verildiyse aşağıdaki satırlar çalışır. |
| 104 | `    print("UYARI: Model yeterli saç bulamadı; elle verilen SAC_KUTUSU kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 105 | `    sol, ust, sag, alt = SAC_KUTUSU` | Saç kutusunun 4 oranını ayrı değişkenlere açar. |
| 106 | `    olcum_maskesi = np.zeros(siniflar.shape, dtype=bool)` | Fotoğrafla aynı boyutta, tamamen 'yanlış' (False) bir maske oluşturur. |
| 107 | `    olcum_maskesi[int(ust * yukseklik):int(alt * yukseklik), int(sol * genislik):int(sag * genislik)] = True` | Oranları piksele çevirip kutunun içini 'doğru' (True) yapar; ölçüm bu kutudan yapılacak. |
| 108 | `    sac_maskesi = olcum_maskesi.copy()` | Önizleme için saç maskesini de aynı kutu yapar. |
| 109 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 110 | `    print("SONUÇ: Fotoğrafta saç bulunamadı (saç görünmüyor, şapka/bone, kel veya insan yok). Analiz yapılamadı.\nİstersen 1. hücrede SAC_KUTUSU ile saç bölgesini elle verebilirsin.")` | Saç bulunamadığını kullanıcıya yazar. |
| 111 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 112 | `    parlak_oran = np.mean(goruntu[olcum_maskesi].max(axis=1) >= 250)` | Saç piksellerinden kaçı "patlamış" (beyaza doymuş)?. |
| 113 | `    if parlak_oran > 0.10:` | Saç piksellerinin %10'undan fazlası patlamışsa aşağıdaki uyarı verilir. |
| 114 | `        print(f"UYARI: Saçın %{100 * parlak_oran:.0f}'i aşırı parlak (flaş veya güçlü ışık); sonuç olduğundan açık çıkabilir.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 115 | `    for sinif_no, sinif_adi in [(3, "yüz derisi (kaş, göz, sakal dahil)"), (4, "giysi"), (0, "arka plan")]:` | Yüz derisi, giysi ve arka plan sınıfları için sırayla kontrol yapar. |
| 116 | `        print(f"Ölçüme giren {sinif_adi} pikseli: {np.sum(olcum_maskesi & (siniflar == sinif_no))}")` | Hem ölçülecek hem bu sınıfta olan piksel sayısı. |
| 117 | `renkli = goruntu.copy()` | Kanıt görselini boyamak için fotoğrafın bir kopyasını alır. |
| 118 | `renkli[siniflar == 3] = (255, 140, 0)` | Yüz derisi turuncu. |
| 119 | `renkli[siniflar == 4] = (0, 80, 255)` | Giysi mavi. |
| 120 | `renkli[sac_maskesi] = np.where(olcum_maskesi[sac_maskesi, np.newaxis], (0, 220, 0), (255, 255, 0))` | Ölçülen saç yeşil, ölçüme katılmayan saç kenarı ve uçları sarı. |
| 121 | `kanit = cv2.addWeighted(goruntu, 0.5, renkli, 0.5, 0)` | Iki görüntüyü yarı yarıya karıştır. |
| 122 | `plt.figure(figsize=(12, 6))` | Geniş çizim alanı. |
| 123 | `plt.imshow(np.hstack([goruntu, kanit]))` | Fotoğrafı ve kanıt görselini yan yana birleştirip çizer. |
| 124 | `plt.title("Solda: fotoğraf \| Sağda: yeşil = ölçülen saç, sarı = saçın ölçülmeyen kenarı, turuncu = yüz, mavi = giysi")` | Çizimin başlığını yazar. |
| 125 | `plt.axis("off")` | Eksen çizgilerini ve sayılarını gizler. |
| 126 | `plt.show()` | Çizimi ekranda gösterir. |

## Hücre 4. Işık düzeltmesi (beyaz dengesi)

| No | Kod | Açıklama |
|---|---|---|
| 127 | `def isik_duzelt(resim, a4_kutusu):` | Beyaz referansa göre ışığı düzelten fonksiyonu tanımlar. |
| 128 | `    resim = resim.astype(np.float32)` | Çarpma için ondalıklı sayıya çevir. |
| 129 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 130 | `    k_sol, k_ust, k_sag, k_alt = a4_kutusu` | Kağıt kutusunun 4 oranını ayrı değişkenlere açar. |
| 131 | `    kagit = resim[int(k_ust * boy):int(k_alt * boy), int(k_sol * en):int(k_sag * en)]` | Oranları piksele çevirip kağıt bölgesini keser. |
| 132 | `    referans = np.maximum(kagit.mean(axis=(0, 1)), 1)` | Kağıdın ortalama rengi (R, G, B); 0'a bölmemek için en az 1. |
| 133 | `    return np.clip(resim * (255 / referans), 0, 255).astype(np.uint8)` | Her kanalı, kağıt 255 (tam beyaz) olacak şekilde ölçekle. |
| 134 | `def beyaz_kagit_bul(resim, siniflar):` | Fotoğraftaki beyaz kağıdı otomatik bulan fonksiyonu tanımlar. |
| 135 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 136 | `    gri = cv2.cvtColor(resim, cv2.COLOR_RGB2GRAY)` | Parlaklık görüntüsü. |
| 137 | `    aday = (gri >= 0.85 * np.percentile(gri, 99.5)) & np.isin(siniflar, [0, 5])` | En parlak bölgeye yakın pikseller; yalnızca arka plan / eşya (saç, ten, giysi değil). |
| 138 | `    aday = cv2.morphologyEx(aday.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))` | Küçük parlak noktaları sil. |
| 139 | `    konturlar, _ = cv2.findContours(aday, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)` | Parlak bölgelerin dış çizgileri. |
| 140 | `    for kontur in sorted(konturlar, key=cv2.contourArea, reverse=True):` | En büyükten küçüğe. |
| 141 | `        alan = cv2.contourArea(kontur)` | Bölgenin alanını (piksel sayısı) hesaplar. |
| 142 | `        if alan < 0.01 * boy * en:` | Fotoğrafın %1'inden küçükse kağıt sayılmaz (gerisi daha da küçük). |
| 143 | `            break` | Bölgeler büyükten küçüğe sıralı olduğu için gerisine bakmadan döngüden çıkar. |
| 144 | `        x, y, w, h = cv2.boundingRect(kontur)` | Bölgeyi saran dikdörtgen. |
| 145 | `        if x <= 2 or y <= 2 or x + w >= en - 2 or y + h >= boy - 2:` | Resmin kenarına değiyorsa duvar/fon olabilir: atla. |
| 146 | `            continue` | Bu öğeyi (dosya veya bölge) atlayıp döngüdeki sıradakine geçer. |
| 147 | `        kose = cv2.approxPolyDP(kontur, 0.03 * cv2.arcLength(kontur, True), True)` | Çizgiyi köşelere indirge. |
| 148 | `        if len(kose) == 4 and alan / (w * h) >= 0.8:` | 4 köşeli ve dikdörtgeni dolduruyorsa: kağıt. |
| 149 | `            pay_x, pay_y = 0.15 * w, 0.15 * h` | Kenarlardaki gölgeden kaçınmak için içeriden al. |
| 150 | `            return ((x + pay_x) / en, (y + pay_y) / boy, (x + w - pay_x) / en, (y + h - pay_y) / boy)` | Kağıdın içeriden alınmış yerini 0-1 oranları olarak döndürür. |
| 151 | `if A4_KUTUSU is None:` | Kullanıcı kağıdın yerini vermediyse otomatik ara. |
| 152 | `    A4_KUTUSU = beyaz_kagit_bul(goruntu, siniflar)` | Fotoğrafta beyaz kağıdı otomatik arar. |
| 153 | `    if A4_KUTUSU is not None:` | Kağıt bulunduysa aşağıdaki mesaj yazılır. |
| 154 | `        print(f"Fotoğrafta beyaz kağıt otomatik bulundu: {tuple(round(oran, 2) for oran in A4_KUTUSU)}")` | Ekrana bilgi / sonuç yazar. |
| 155 | `isik_duzeltildi = A4_KUTUSU is not None` | Beyaz referans var mı?. |
| 156 | `goruntu_duzeltilmis = isik_duzelt(goruntu, A4_KUTUSU) if isik_duzeltildi else goruntu` | Referans yoksa fotoğraf olduğu gibi kullanılır. |
| 157 | `if isik_duzeltildi:` | Beyaz referans varsa ışık düzeltmesi yapılır. |
| 158 | `    print("Beyaz referansa göre ışık düzeltmesi yapıldı.")` | Ekrana bilgi / sonuç yazar. |
| 159 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 160 | `    print("Not: Beyaz referans yok (fotoğrafta beyaz kağıt bulunamadı); ışık düzeltmesi yapılmadı, sonuç ±1-2 seviye, karanlık fotoğrafta daha da fazla kayabilir.\nİpucu: Fotoğrafı, koyu veya renkli bir zeminin önünde tutulan beyaz bir A4 kağıtla çekersen ışık otomatik düzeltilir.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 5. Saç rengini ölç (Lab, medyan), seviyesini ve tonunu bul

| No | Kod | Açıklama |
|---|---|---|
| 161 | `SEVIYE_RGB = np.array([(12, 10, 10), (35, 25, 20), (60, 40, 28), (90, 60, 40), (120, 85, 55),` | 10 seviyenin referans RGB renklerini tanımlar (1-5. seviyeler bu satırda). |
| 162 | `                       (150, 110, 70), (175, 135, 85), (200, 160, 105), (220, 185, 125), (240, 215, 160)])` | Referans renklerin devamı (6-10. seviyeler). |
| 163 | `def lab_cevir(pikseller):` | RGB pikselleri Lab'a çeviren fonksiyonu tanımlar. |
| 164 | `    return cv2.cvtColor(pikseller.reshape(-1, 1, 3).astype(np.float32) / 255, cv2.COLOR_RGB2LAB).reshape(-1, 3)` | 0-1 ondalık giriş: L 0-100 aralığında çıkar; her satır bir pikselin (L, a, b) değeri. |
| 165 | `SEVIYE_LAB = lab_cevir(SEVIYE_RGB)` | Tablodaki 10 rengin Lab karşılığı. |
| 166 | `def rengi_olc(pikseller):` | Piksellerin tipik rengini ve seviyesini bulan fonksiyonu tanımlar. |
| 167 | `    lab_medyan = np.median(lab_cevir(pikseller), axis=0)` | Her kanalın ortanca değeri: parlama ve gölgeden az etkilenir. |
| 168 | `    return lab_medyan, np.argmin(np.abs(SEVIYE_LAB[:, 0] - lab_medyan[0])) + 1` | Tipik renk ve açıklığı (L) en yakın tablo seviyesi. |
| 169 | `def tonu_bul(lab, seviye):` | Bir rengin tonunu (siyah, doğal, küllü, altın, kızıl, gri, fantezi) bulan fonksiyonu tanımlar. |
| 170 | `    L, a, b = lab` | L açıklık, a yeşil-kırmızı, b mavi-sarı. |
| 171 | `    doygunluk = np.hypot(a, b)` | Rengin canlılığı (C): 0 = gri, büyüdükçe canlı. |
| 172 | `    renk_acisi = np.degrees(np.arctan2(b, a))` | Rengin yönü (h): ~45 kızıl, ~75 kahve/sarı, eksi = mavi/pembe. |
| 173 | `    referans_doygunluk = np.hypot(SEVIYE_LAB[seviye - 1, 1], SEVIYE_LAB[seviye - 1, 2])` | Aynı seviyedeki doğal saçın canlılığı. |
| 174 | `    if L < 20 and doygunluk < 12:` | Renk çok koyu ve neredeyse renksizse aşağıdaki satır çalışır. |
| 175 | `        return "siyah / çok koyu (ton ayırt edilemez)"` | Tonu "siyah / çok koyu (ton ayırt edilemez)" olarak döndürür. |
| 176 | `    if doygunluk < 8 and L >= 45:` | Renk renksiz ama açıksa aşağıdaki satır çalışır. |
| 177 | `        return "gri / beyaz (pigmentsiz)"` | Tonu "gri / beyaz (pigmentsiz)" olarak döndürür. |
| 178 | `    if doygunluk >= 20 and not (15 <= renk_acisi <= 100):` | Doğal saç renk açısı dışında, canlı bir renk. |
| 179 | `        if -45 <= renk_acisi < 15:` | Renk açısı pembe-mor aralığındaysa aşağıdaki satır çalışır. |
| 180 | `            return "fantezi: pembe / mor"` | Tonu "fantezi: pembe / mor" olarak döndürür. |
| 181 | `        if -135 <= renk_acisi < -45:` | Renk açısı mavi-mor aralığındaysa aşağıdaki satır çalışır. |
| 182 | `            return "fantezi: mavi / mor"` | Tonu "fantezi: mavi / mor" olarak döndürür. |
| 183 | `        return "fantezi: yeşil / turkuaz"` | Tonu "fantezi: yeşil / turkuaz" olarak döndürür. |
| 184 | `    if a >= 20 and renk_acisi <= 60:` | Kırmızı payı yüksek. |
| 185 | `        return "kızıl / bakır"` | Tonu "kızıl / bakır" olarak döndürür. |
| 186 | `    if doygunluk < 0.6 * referans_doygunluk:` | Aynı seviyedeki doğal saçtan belirgin soluk. |
| 187 | `        return "küllü / soğuk"` | Tonu "küllü / soğuk" olarak döndürür. |
| 188 | `    if doygunluk > 1.3 * referans_doygunluk:` | Aynı seviyedeki doğal saçtan belirgin canlı. |
| 189 | `        return "altın / sıcak"` | Tonu "altın / sıcak" olarak döndürür. |
| 190 | `    return "doğal"` | Tonu "doğal" olarak döndürür. |
| 191 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 192 | `    sac_pikselleri = goruntu_duzeltilmis[olcum_maskesi]` | Yalnızca saç maskesindeki pikseller. |
| 193 | `    sac_lab, sac_seviye = rengi_olc(sac_pikselleri)` | Saçın tipik rengini (Lab) ve seviyesini ölçer. |
| 194 | `    sac_tonu = tonu_bul(sac_lab, sac_seviye)` | Saçın tonunu bulur. |
| 195 | `    seviye_araligi = f"{sac_seviye}" if isik_duzeltildi else f"{sac_seviye} (beyaz referans yok: muhtemelen {max(1, sac_seviye - 1)}-{min(10, sac_seviye + 1)})"` | Beyaz referans yoksa ±1 aralık. |
| 196 | `    print(f"Saç seviyesi: {seviye_araligi}  (1 = siyah, 10 = açık sarı)")` | Ekrana bilgi / sonuç yazar. |
| 197 | `    print(f"Saç tonu: {sac_tonu}   (Lab: L = {sac_lab[0]:.1f}, a = {sac_lab[1]:.1f}, b = {sac_lab[2]:.1f})")` | Ekrana bilgi / sonuç yazar. |
| 198 | `    if sac_tonu.startswith("gri") or sac_tonu.startswith("fantezi"):` | Saç gri/beyaz veya fantezi renkse aşağıdaki not yazılır. |
| 199 | `        print("Not: Gri/beyaz ve fantezi renklerde 1-10 seviye ölçeği yalnızca yaklaşık açıklığı gösterir.")` | Ekrana bilgi / sonuç yazar. |
| 200 | `    piksel_satirlari = np.nonzero(olcum_maskesi)[0]` | Her saç pikselinin fotoğraftaki satır numarası. |
| 201 | `    ust_sinir, alt_sinir = np.percentile(piksel_satirlari, [33, 67])` | Saçın üst ve alt üçte biri. |
| 202 | `    ust_lab, ust_seviye = rengi_olc(sac_pikselleri[piksel_satirlari <= ust_sinir])` | Saçın üst üçte biri. |
| 203 | `    alt_lab, alt_seviye = rengi_olc(sac_pikselleri[piksel_satirlari >= alt_sinir])` | Saçın alt üçte biri (uçlar). |
| 204 | `    renksiz_orta_ton = 20 <= sac_lab[0] < 45 and np.hypot(sac_lab[1], sac_lab[2]) < 8` | Orta açıklıkta ama renksiz: doğal saçta olmaz (20 altı: doğal siyah-koyu kahve). |
| 205 | `    parlama_suphesi = renksiz_orta_ton or (ust_lab[0] - alt_lab[0] > 8 and not sac_tonu.startswith("gri"))` | Ya da saçın üstü altından çok açık. |
| 206 | `    if parlama_suphesi:` | Parlama şüphesi varsa kullanıcıya uyarı yazılır / rapora uyarı satırı eklenir. |
| 207 | `        print("UYARI: Saçta tepeden gelen ışık parlaması olabilir; saç olduğundan açık ve gri görünüyor, seviye yüksek çıkmış olabilir.\nLütfen fotoğrafı daha düzenli çek: tepe lambasının hemen altında değil, önden gelen yumuşak ışıkta (ör. pencereye karşı), flaşsız ve saça doğrudan ışık vurmadan.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 208 | `    renk_esit_degil = abs(int(ust_seviye) - int(alt_seviye)) >= 2 and not parlama_suphesi` | 2+ seviye fark: dip ve uçlar farklı renkte. |
| 209 | `    if renk_esit_degil:` | Saçın üstü ile uçları arasında 2+ seviye fark varsa not yazılır. |
| 210 | `        print(f"Not: Saçın üst kısmı {ust_seviye}. seviye, uçları {alt_seviye}. seviye; renk eşit dağılmamış (uzamış dip, ombre veya güneşte açılma olabilir). Yukarıdaki seviye tüm saçın ortancasıdır; boyamada dip ve uçlar ayrı ele alınabilir.")` | Ekrana bilgi / sonuç yazar. |

## Hücre 6. Hedef boya ile karşılaştırma ve olası sonuç

| No | Kod | Açıklama |
|---|---|---|
| 211 | `def boya_rengini_bul(yol):` | Hedef renk görselinden renk piksellerini çıkaran fonksiyonu tanımlar. |
| 212 | `    resim_bgr = resim_oku(yol)` | Görseli `resim_oku` ile okur (Türkçe karakterli yol desteği). |
| 213 | `    if resim_bgr is None:` | Görsel okunamadıysa aşağıdaki satır çalışır. |
| 214 | `        return None, "okunamadı"` | Görsel okunamadığı için piksel yerine None ve 'okunamadı' bilgisini döndürür. |
| 215 | `    resim = cv2.cvtColor(resim_bgr, cv2.COLOR_BGR2RGB)` | Görseli BGR'den RGB'ye çevirir. |
| 216 | `    olcum, _, siniflar_b, _ = sac_maskesi_bul(resim)` | Kutudaki modelin saçını aynı yöntemle bul. |
| 217 | `    if olcum.sum() >= MIN_SAC_PIKSELI:` | Görselde yeterli saç bulunduysa aşağıdaki satır çalışır. |
| 218 | `        return resim[olcum], "görseldeki modelin saçından"` | Görseldeki modelin saç piksellerini ve kaynağını döndürür. |
| 219 | `    boy, en = resim.shape[:2]` | Görüntünün yüksekliğini (boy) ve genişliğini (en) alır. |
| 220 | `    orta_alan = np.s_[boy // 4:3 * boy // 4, en // 4:3 * en // 4]` | Görselin ortadaki yarısı. |
| 221 | `    orta = resim[orta_alan][~np.isin(siniflar_b[orta_alan], [2, 3, 4])]` | Ten, yüz ve giysi pikselleri ölçülmesin. |
| 222 | `    renkli = orta[orta.min(axis=1) < 235]` | Beyaz (kağıt/fon) pikselleri at. |
| 223 | `    return (renkli if len(renkli) > 0 else orta), "görselin ortasındaki renkten"` | Hepsi beyazsa hepsini kullan. |
| 224 | `ALT_PIGMENT = {1: "kırmızı", 2: "kırmızı", 3: "kırmızı-turuncu", 4: "kızıl-turuncu", 5: "turuncu",` | Her seviyede saç açılırken ortaya çıkan doğal alt tonların sözlüğü (1-5. seviyeler). |
| 225 | `               6: "turuncu", 7: "turuncu-sarı", 8: "sarı-turuncu", 9: "sarı", 10: "açık sarı"}` | Saç açılırken ortaya çıkan doğal alt ton. |
| 226 | `def boyama_yorumu(sac_seviye, sac_tonu, hedef_seviye, hedef_tonu, onceden_boyali):` | Olası boyama sonucunu kurallarla açıklayan fonksiyonu tanımlar. |
| 227 | `    fark = hedef_seviye - sac_seviye` | Artı: açmak gerekiyor, eksi: koyulaştırma. |
| 228 | `    cumleler = []` | Açıklama cümlelerini toplamak için boş bir liste açar. |
| 229 | `    beklenen = min(hedef_seviye, sac_seviye + 3)` | Boya tek seferde en fazla yaklaşık 3 seviye açar. |
| 230 | `    if hedef_tonu.startswith("fantezi") and sac_seviye < 8:` | Hedef fantezi renk ve saç 8. seviyeden koyuysa aşağıdaki satırlar çalışır. |
| 231 | `        beklenen = sac_seviye` | Saç açılamayacağı için beklenen seviye saçın kendi seviyesi olur. |
| 232 | `        cumleler.append("Fantezi renkler (pembe, mavi, yeşil...) koyu saçta görünmez; önce saçı yaklaşık 8-10. seviyeye açmak gerekir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 233 | `    elif fark <= 0:` | Hedef saçtan koyu veya aynıysa (koyulaştırma) aşağıdaki satırlar çalışır. |
| 234 | `        cumleler.append("Hedef renk saçından koyu veya aynı seviyede: koyulaştırma boyayla genellikle tek seferde olur.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 235 | `        if fark <= -3:` | 3 seviye veya daha fazla koyulaşma varsa ek uyarı eklenir. |
| 236 | `            cumleler.append("Çok fazla koyulaşma var: renk beklenenden koyu ve düz görünebilir; bir ara ton denemek daha güvenlidir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 237 | `    elif onceden_boyali:` | Açmak gerekiyor ve saç önceden boyalıysa aşağıdaki satırlar çalışır. |
| 238 | `        beklenen = sac_seviye` | Saç açılamayacağı için beklenen seviye saçın kendi seviyesi olur. |
| 239 | `        cumleler.append("Saç daha önce boyanmış: boya, eski boyayı açmaz. Önce renk açıcı / boya sökücü gerekir; yoksa saç yaklaşık bu seviyede kalır, yalnızca tonu değişir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 240 | `    elif fark <= 2:` | 1-2 seviye açmak gerekiyorsa aşağıdaki satır çalışır. |
| 241 | `        cumleler.append(f"Kalıcı boyalar genellikle 1-2 seviye açabilir: hedefe ({hedef_seviye}. seviye) yakın sonuç beklenir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 242 | `    elif fark <= 4:` | 3-4 seviye açmak gerekiyorsa aşağıdaki satırlar çalışır. |
| 243 | `        cumleler.append(f"{fark} seviye açmak gerekiyor: yüksek açıcı (high-lift) boya gerekir; tek seferde yaklaşık {beklenen}. seviyeye çıkılabilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 244 | `    else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 245 | `        cumleler.append(f"{fark} seviye açmak gerekiyor: boya tek başına bu farkı kapatamaz (yaklaşık en fazla 3 seviye açar). Önce saç açıcı (dekolorasyon) gerekir, birden fazla seans olabilir; profesyonel destek önerilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 246 | `    if beklenen > sac_seviye:` | Saç açılacaksa ortaya çıkacak alt ton açıklaması eklenir. |
| 247 | `        cumleler.append(f"Saç {beklenen}. seviyeye açılırken {ALT_PIGMENT[beklenen]} bir alt ton ortaya çıkar; hedef ton küllü/soğuksa bu sıcaklık görünebilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 248 | `    if sac_tonu.startswith("gri"):` | Saç gri/beyazsa ek öneri eklenir. |
| 249 | `        cumleler.append("Gri/beyaz saçta boyanın tutması için 'beyaz kapatma' özellikli boya önerilir.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 250 | `    cumleler.append("Bu bir tahmindir: gerçek sonuç boyanın markasına, oksidan oranına, bekleme süresine ve saçın yapısına bağlıdır.")` | Olası sonuç açıklamasına bu cümleyi ekler. |
| 251 | `    return beklenen, cumleler` | Beklenen seviyeyi ve açıklama cümlelerini döndürür. |
| 252 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 253 | `    hedef_pikseller = np.array([BOYA_RENGI])` | Varsayılan: ayardaki RGB rengi. |
| 254 | `    hedef_kaynagi = "BOYA_RENGI ayarından"` | Hedef rengin nereden geldiğini (raporda göstermek için) yazar. |
| 255 | `    if BOYA_GORSELI is not None:` | Bir hedef renk görseli verildiyse aşağıdaki satırlar çalışır. |
| 256 | `        pikseller, nereden = boya_rengini_bul(BOYA_GORSELI)` | Görselden hedef renk piksellerini ve nereden alındığını bulur. |
| 257 | `        if pikseller is None:` | Görsel okunamadıysa aşağıdaki uyarı verilir. |
| 258 | `            print(f"UYARI: '{BOYA_GORSELI}' okunamadı; BOYA_RENGI kullanılıyor.")` | Kullanıcıya bir uyarı yazar (program durmaz). |
| 259 | `        else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 260 | `            hedef_pikseller = pikseller` | Hedef renk olarak görselden çıkan pikselleri kullanır. |
| 261 | `            hedef_kaynagi = f"'{BOYA_GORSELI}' görselinden, {nereden}"` | Hedef rengin kaynağını görsel adıyla birlikte yazar. |
| 262 | `    hedef_lab, hedef_seviye = rengi_olc(hedef_pikseller)` | Hedef rengin Lab değerini ve seviyesini ölçer. |
| 263 | `    hedef_tonu = tonu_bul(hedef_lab, hedef_seviye)` | Hedef rengin tonunu bulur. |
| 264 | `    seviye_farki = hedef_seviye - sac_seviye` | Artı ise hedef daha açık. |
| 265 | `    delta_e = np.linalg.norm(hedef_lab - sac_lab)` | ΔE: Lab'da iki renk arası uzaklık. |
| 266 | `    print(f"Hedef renk ({hedef_kaynagi}): seviye {hedef_seviye}, ton: {hedef_tonu}")` | Ekrana bilgi / sonuç yazar. |
| 267 | `    print(f"Fark: {seviye_farki:+d} seviye, ΔE = {delta_e:.1f}")` | Ekrana bilgi / sonuç yazar. |
| 268 | `    beklenen_seviye, cumleler = boyama_yorumu(sac_seviye, sac_tonu, hedef_seviye, hedef_tonu, ONCEDEN_BOYALI)` | Olası sonucu kurallarla hesaplar: beklenen seviye ve açıklamalar. |
| 269 | `    print(f"\nOlası sonuç: yaklaşık {beklenen_seviye}. seviye")` | Ekrana bilgi / sonuç yazar. |
| 270 | `    for cumle in cumleler:` | Açıklama cümlelerini sırayla dolaşır. |
| 271 | `        print(" -", cumle)` | Ekrana bilgi / sonuç yazar. |

## Hücre 7. Renk önizlemesi: YALNIZCA saçın rengi değişir (yüz, kaş, göz, ten, giysi aynı kalır; saçın dokusu korunur). Görsel 8. hücredeki raporda gösterilir

| No | Kod | Açıklama |
|---|---|---|
| 272 | `def saci_boya(resim, maske, siniflar, kaynak_lab, hedef_lab):` | Yalnızca saçın rengini değiştiren önizleme fonksiyonunu tanımlar. |
| 273 | `    lab = cv2.cvtColor(resim.astype(np.float32) / 255, cv2.COLOR_RGB2LAB)` | Fotoğrafı Lab'a çevir (L 0-100). |
| 274 | `    olcek = np.clip((hedef_lab[0] + 10) / (kaynak_lab[0] + 10), 0.4, 1.6)` | Doku (açık-koyu farkları) hedefin açıklığına göre büyür/küçülür; sınır, metal gibi parlamayı önler. |
| 275 | `    kalinlik = max(2, min(resim.shape[:2]) // 150)` | Saç kenarından içe doğru geçiş bandının kalınlığı (piksel). |
| 276 | `    degismez = (siniflar >= 2) \| ((siniflar == 0) & ~olcum_maskesi & (np.abs(lab[:, :, 0] - kaynak_lab[0]) > 30))` | Yüz, ten, giysi ve saça benzemeyen arka plan kesinlikle değişmez. |
| 277 | `    icerlik = np.clip(cv2.distanceTransform((maske & ~degismez).astype(np.uint8), cv2.DIST_L2, 3) / kalinlik, 0, 1)` | Kenarda 0, saçın içinde 1. |
| 278 | `    fark = (lab[:, :, 0] - kaynak_lab[0]) * olcek * icerlik` | Pikselin saçın tipik açıklığından farkı (kenarda 0: parlama hâlesi olmasın). |
| 279 | `    lab[:, :, 0] = np.clip(hedef_lab[0] + np.minimum(fark, 30 * np.tanh(fark / 30)), 0, 100)` | Açıklık: gölgeler olduğu gibi kalır, aşırı parlak teller yumuşatılır (en fazla +30). |
| 280 | `    lab[:, :, 1:] = (hedef_lab[1:] + (lab[:, :, 1:] - kaynak_lab[1:]) * min(olcek, 1) * icerlik[:, :, np.newaxis]) * np.clip(lab[:, :, :1] / max(hedef_lab[0], 1), 0.5, 1)` | Renk (a, b): gölgedeki teller gerçek saçtaki gibi daha soluk. |
| 281 | `    yeni_rgb = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2RGB), 0, 1)` | Yeni Lab görüntüyü RGB'ye çevirir ve 0-1 aralığına sıkıştırır. |
| 282 | `    genis = cv2.dilate(maske.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=max(1, min(resim.shape[:2]) // 300))` | Maskeyi hafif genişlet: kenardaki eski renkli tel kalıntıları da boyansın. |
| 283 | `    agirlik = cv2.GaussianBlur(genis.astype(np.float32), (0, 0), max(1.0, min(resim.shape[:2]) / 500))[:, :, np.newaxis]` | Saçta 1, dışında 0, kenarda yumuşak geçiş (miktarı fotoğraf boyutuna göre). |
| 284 | `    agirlik[degismez] = 0` | Değişmeyecek piksellerin boya ağırlığını sıfırlar. |
| 285 | `    return ((resim / 255 * (1 - agirlik) + yeni_rgb * agirlik) * 255).round().astype(np.uint8)` | Saçta yeni renk, dışında orijinal. |
| 286 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 287 | `    kaynak_lab, _ = rengi_olc(goruntu[olcum_maskesi])` | Fotoğraftaki (ışığı düzeltilmemiş) saç rengi. |
| 288 | `    if beklenen_seviye == hedef_seviye:` | Hedefe ulaşılabiliyorsa aşağıdaki satır çalışır. |
| 289 | `        olasi_lab = hedef_lab` | Hedefe ulaşılabilir. |
| 290 | `    elif beklenen_seviye == sac_seviye:` | Saç açılamıyorsa aşağıdaki satır çalışır. |
| 291 | `        olasi_lab = np.array([sac_lab[0], hedef_lab[1], hedef_lab[2]])` | Açılamaz: açıklık aynı, yalnızca ton değişir. |
| 292 | `    else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 293 | `        olasi_lab = SEVIYE_LAB[beklenen_seviye - 1]` | Kısmen açılır: beklenen seviyenin doğal (sıcak) rengi. |
| 294 | `    olasi = saci_boya(goruntu, sac_maskesi, siniflar, kaynak_lab, olasi_lab)` | Saçı olası sonuca boyanmış önizlemeyi üretir. |
| 295 | `    for sinif_no, sinif_adi in [(3, "yüz derisi (kaş, göz dahil)"), (4, "giysi")]:` | Yüz derisi ve giysi sınıfları için sırayla kontrol yapar. |
| 296 | `        print(f"Önizlemede rengi değişen {sinif_adi} pikseli: {np.sum(np.any(olasi != goruntu, axis=2) & (siniflar == sinif_no))}")` | Ekrana bilgi / sonuç yazar. |

## Hücre 8. Analiz raporu: yüklenen fotoğraf ile program çıktısı yan yana, analizler altta (ayrıca PNG olarak kaydedilir)

| No | Kod | Açıklama |
|---|---|---|
| 297 | `def lab_rgb(lab):` | Tek bir Lab rengini ekranda gösterilebilir RGB'ye çeviren fonksiyonu tanımlar. |
| 298 | `    return np.clip(cv2.cvtColor(np.array([[lab]], dtype=np.float32), cv2.COLOR_LAB2RGB)[0, 0], 0, 1)` | Tek bir Lab rengini 0-1 RGB'ye çevir (renk kareleri için). |
| 299 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 300 | `    satirlar = [f"SAÇ: seviye {seviye_araligi}   \|   ton: {sac_tonu}",` | Rapor satırları listesini başlatır; ilk satır saç seviyesi ve tonu. |
| 301 | `                f"Saç bölgesi: fotoğrafın %{100 * olcum_maskesi.mean():.1f}'i   \|   ölçüme giren yüz pikseli: {np.sum(olcum_maskesi & (siniflar == 3))}, giysi pikseli: {np.sum(olcum_maskesi & (siniflar == 4))}",` | İkinci satır: saç bölgesinin oranı, ölçüme giren yüz ve giysi pikseli. |
| 302 | `                f"Işık düzeltmesi: {'yapıldı (beyaz referans)' if isik_duzeltildi else 'yapılmadı (beyaz referans yok)'}   \|   kişi sayısı: {max(kisi_sayisi, 1)}"]` | Üçüncü satır: ışık düzeltmesi yapıldı mı, kişi sayısı; listeyi kapatır. |
| 303 | `    if parlama_suphesi:` | Parlama şüphesi varsa kullanıcıya uyarı yazılır / rapora uyarı satırı eklenir. |
| 304 | `        satirlar.append("UYARI: Tepeden ışık parlaması olabilir; seviye yüksek çıkmış olabilir. Fotoğrafı önden gelen yumuşak ışıkta tekrar çek.")` | Raporun yazı kısmına bu satırı ekler. |
| 305 | `    if renk_esit_degil:` | Saçın üstü ile uçları arasında 2+ seviye fark varsa not yazılır. |
| 306 | `        satirlar.append(f"Not: Renk eşit değil: üst kısım {ust_seviye}. seviye, uçlar {alt_seviye}. seviye (dip/uç farkı, ombre veya güneş açması).")` | Raporun yazı kısmına bu satırı ekler. |
| 307 | `    satirlar.append(f"HEDEF: seviye {hedef_seviye}, ton: {hedef_tonu}  ({hedef_kaynagi})")` | Raporun yazı kısmına bu satırı ekler. |
| 308 | `    satirlar.append(f"FARK: {seviye_farki:+d} seviye, ΔE = {delta_e:.1f}")` | Raporun yazı kısmına bu satırı ekler. |
| 309 | `    satirlar.append(f"OLASI SONUÇ: yaklaşık {beklenen_seviye}. seviye")` | Raporun yazı kısmına bu satırı ekler. |
| 310 | `    for cumle in cumleler:` | Açıklama cümlelerini sırayla dolaşır. |
| 311 | `        satirlar.extend(textwrap.wrap("- " + cumle, 95))` | Uzun cümleyi 95 karakterlik satırlara böl. |
| 312 | `    cikti_resmi = olasi` | Sağdaki görsel: olası sonuç önizlemesi. |
| 313 | `    cikti_basligi = f"Program çıktısı: olası sonuç (~{beklenen_seviye}. seviye)"` | Sağdaki görselin başlığını yazar. |
| 314 | `else:` | Yukarıdaki koşullar sağlanmazsa aşağıdaki satırlar çalışır. |
| 315 | `    satirlar = ["SONUÇ: Fotoğrafta saç bulunamadı; analiz yapılamadı."]` | Saç yoksa raporda yalnızca bu satır yazar. |
| 316 | `    cikti_resmi = kanit` | Saç yoksa sağda bölütleme kanıtı gösterilir. |
| 317 | `    cikti_basligi = "Program çıktısı: bölütleme (saç bulunamadı)"` | Saç bulunamadığında sağdaki görselin başlığını yazar. |
| 318 | `fig = plt.figure(figsize=(14, 10))` | Rapor için 14×10 inç büyüklüğünde bir çizim alanı açar. |
| 319 | `for sol_kenar, resim, baslik in [(0.02, goruntu, "Yüklenen fotoğraf"), (0.51, cikti_resmi, cikti_basligi)]:` | Üstte yan yana iki fotoğraf. |
| 320 | `    eksen = fig.add_axes([sol_kenar, 0.42, 0.47, 0.48], title=baslik)` | Konum: sol, alt, genişlik, yükseklik (0-1) ve başlık. |
| 321 | `    eksen.imshow(resim)` | Fotoğrafı bu alana çizer. |
| 322 | `    eksen.axis("off")` | Alanın eksen çizgilerini ve sayılarını gizler. |
| 323 | `alt = fig.add_axes([0.02, 0.0, 0.96, 0.40])` | Altta renk kareleri ve yazılar. |
| 324 | `alt.axis("off")` | Alt alanın eksen çizgilerini gizler. |
| 325 | `if analiz_var:` | Analiz yapılabiliyorsa (saç bulunduysa) aşağıdaki satırlar çalışır. |
| 326 | `    for sira, (lab, etiket) in enumerate([(sac_lab, "Şu anki saç"), (hedef_lab, "Hedef renk"), (olasi_lab, "Olası sonuç")]):` | Üç rengi (şu anki, hedef, olası) adlarıyla sırayla dolaşır. |
| 327 | `        alt.add_patch(plt.Rectangle((0.01 + 0.12 * sira, 0.65), 0.10, 0.28, color=lab_rgb(lab)))` | Solda renk karesi. |
| 328 | `        alt.text(0.06 + 0.12 * sira, 0.61, etiket, ha="center", va="top", fontsize=9)` | Karenin altına adı. |
| 329 | `for sira, satir in enumerate(satirlar):` | Raporun yazı satırlarını sırayla dolaşır. |
| 330 | `    alt.text(0.38, 0.95 - 0.07 * sira, satir, fontsize=10, va="top")` | Sağda yazılar, alt alta. |
| 331 | `fig.suptitle("Saç Rengi Ölçer - Analiz Raporu (önizleme yaklaşıktır, gerçek boyama sonucu değildir)", fontsize=13)` | Bütün çizimin üst başlığını yazar. |
| 332 | `os.makedirs("ciktilar", exist_ok=True)` | Rapor klasörü yoksa oluştur. |
| 333 | `rapor_yolu = "ciktilar/" + FOTOGRAF.replace("\\", "/").split("/")[-1].rsplit(".", 1)[0] + "_analiz.png"` | Fotoğrafın adından (uzantısız) rapor dosyasının yolunu oluşturur: ciktilar/<ad>_analiz.png. |
| 334 | `fig.savefig(rapor_yolu, dpi=120, bbox_inches="tight")` | Raporu PNG olarak kaydet. |
| 335 | `plt.show()` | Çizimi ekranda gösterir. |
| 336 | `print(f"Rapor kaydedildi: {rapor_yolu}")` | Ekrana bilgi / sonuç yazar. |

## Hücre 9. Sentetik test (fotoğraf gerekmez)

| No | Kod | Açıklama |
|---|---|---|
| 337 | `TEST_A4 = (0.75, 0.0, 1.0, 0.25)` | Test görüntüsünde kağıdın yeri (sağ üst). |
| 338 | `ISIKLAR = {"normal": (1.0, 1.0, 1.0), "sarı": (1.0, 0.9, 0.7), "mavi": (0.75, 0.9, 1.0), "loş": (0.5, 0.5, 0.5)}` | Test edilecek 4 ışığın R, G, B çarpanlarını tanımlar. |
| 339 | `for isik_adi, kazanc in ISIKLAR.items():` | Her ışığı adı ve çarpanlarıyla sırayla dolaşır. |
| 340 | `    dogru = np.array([0, 0])` | Doğru bulunan renk sayısı: [düzeltme kapalı, açık]. |
| 341 | `    for i in range(10):` | 10 seviye rengini sırayla dener (i: 0-9). |
| 342 | `        test = np.full((40, 40, 3), SEVIYE_RGB[i], dtype=np.float32)` | Düz saç rengi (gerçek seviye: i + 1). |
| 343 | `        test[0:10, 30:40] = 255` | Sağ üst köşeye beyaz kağıt. |
| 344 | `        bozuk = np.clip(test * kazanc, 0, 255).astype(np.uint8)` | Işık bozulması. |
| 345 | `        duzeltilmis = isik_duzelt(bozuk, TEST_A4)` | Bozuk görüntüye köşedeki kağıda göre ışık düzeltmesi uygular. |
| 346 | `        dogru += [rengi_olc(bozuk[10:, 0:30])[1] == i + 1, rengi_olc(duzeltilmis[10:, 0:30])[1] == i + 1]` | Seviye doğru bulundu mu? (kapalı, açık). |
| 347 | `    print(f"{isik_adi:6} ışık \| doğru seviye: düzeltme kapalı {dogru[0]}/10, açık {dogru[1]}/10")` | Ekrana bilgi / sonuç yazar. |

## Prova soruları

Rastgele satırlar seç ve şu sorulara cevap ver:
1. 3. hücrede `siniflar == 1` ne demek? Neden 1?
2. `cv2.morphologyEx(..., cv2.MORPH_OPEN, ...)` ne işe yarar? Aşındırma (`erode`) ile farkı ne?
3. `lab_cevir` içinde neden 255'e bölüyoruz?
4. `np.median(lab, axis=0)` ne hesaplar? Neden ortalama değil?
5. `rengi_olc` içinde `np.argmin(...) + 1` neden +1?
6. `tonu_bul` içinde `doygunluk` ve `renk_acisi` nedir?
7. `boyama_yorumu` içinde `fark <= 2` durumunda neden hedefe ulaşılır deniyor?
8. `saci_boya` içinde `agirlik[(siniflar >= 2)] = 0` satırı neden kaş ve yüzün değişmediğini garanti eder?
9. `kazanc = 255 / referans` ışığı nasıl düzeltir?
10. Birden fazla kişi varsa hangi satırlar diğer kişinin saçını çıkarır?
