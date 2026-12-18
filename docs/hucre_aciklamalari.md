# Hücre açıklamaları

Notebook'ta yalnızca kod var (6 hücre, 75 satır). Her hücrenin ne yaptığı ve neden öyle yapıldığı burada; rapor ve sunum hazırlarken kullanılacak.

---

# Saç Rengi Ölçer

**Amaç:** Bir saç fotoğrafından saçın rengini ve seviyesini (1-10) ölçmek, seçilen boya rengiyle karşılaştırıp aradaki farkı sayıyla göstermek.

**Not:** Bu bir ölçüm aracıdır; boyanın saçta gerçekte nasıl görüneceğini tahmin etmez, garanti etmez.

**Nasıl kullanılır:**
1. Fotoğrafı `fotograflar` klasörüne koy.
2. Birinci hücrede dosya adını, saç bölgesini, kağıt bölgesini (yoksa `None`) ve boya rengini yaz.
3. Hücreleri sırayla çalıştır (Run All).

**Gerekli paketler:** `pip install opencv-python numpy matplotlib`

---

## 1. Ayarlar
Burası projenin tek değiştirilecek yeri. Fotoğraf değişince sadece bu hücreyi düzenle.
- `FOTOGRAF`: fotoğrafın yolu. Varsayılan değer örnek görüntüdür (`ornek/ornek_sac.png`), böylece notebook fotoğrafsız da çalışır.
- `SAC_KUTUSU`: saçın fotoğrafta nerede olduğunu **oran** olarak verir (0 = sol/üst kenar, 1 = sağ/alt kenar). Oran kullandığımız için fotoğrafın boyutu fark etmez.
- `A4_KUTUSU`: fotoğraftaki beyaz kağıdın (veya beyaz bir duvarın) yeri, aynı oran mantığıyla. Varsayılan değer örnek görüntüdeki kağıttır. **Kendi fotoğrafına geçince bu satırı da değiştir**: kağıt yoksa `None` yaz; bu durumda ışık düzeltmesi yapılmaz.
- `BOYA_RENGI`: karşılaştırılacak boyanın RGB rengi.

---

## 2. Fotoğrafı yükle ve saç bölgesini göster
Fotoğraf `cv2.imread` ile okunur. **Not:** OpenCV, Windows'ta Türkçe karakter içeren tam yolları (ör. `C:\Users\...\Masaüstü\sac.jpg`) okuyamaz; bu yüzden fotoğraf `fotograflar/` klasörüne konup göreli yolla (`fotograflar/sac.jpg`) verilmelidir. iPhone'un HEIC biçimi de okunamaz; fotoğraf JPG olmalıdır.

Fotoğraf okunamazsa (dosya yok, boş, bozuk veya desteklenmeyen biçim) program durmaz: uyarı yazar ve örnek görüntüyle devam eder. Kutu geçersizse (ör. sol > sağ veya 1'den büyük bir değer) yine uyarı yazar ve varsayılan kutuyu kullanır.

Kırmızı kutu ölçüm yapılacak bölgedir: kutunun içinde **sadece saç** olmalı. Görüntünün eksenleri piksel değil 0-1 oran gösterir (`extent`); `SAC_KUTUSU` değerleri doğrudan buradan okunur.

---

## 3. Işık düzeltmesi (beyaz dengesi)
Sarı ampul altında saç daha sarı, gölgede daha mavi görünür. Bu hücre ışığın rengini azaltmak için her renk kanalını (R, G, B) ayrı bir sayıyla çarpar.

- **Beyaz kağıt varsa:** Kağıdın gerçekte beyaz olduğunu biliyoruz. Kağıdın fotoğraftaki ortalama rengi bulunur ve her kanal, kağıt (255, 255, 255) olacak şekilde ölçeklenir. Bu yöntem hem renk kaymasını hem de loş ışığı düzeltir.
- **Kağıt yoksa (`A4_KUTUSU = None`):** Işık düzeltmesi yapılmaz, görüntü olduğu gibi ölçülür.
- **Gray-world neden yok?** İlk sürümde kağıt yoksa **gray-world** ("fotoğrafın ortalaması gri olmalı" varsayımı) kullanılıyordu. Saç kareyi kapladığında bu varsayım yanlış olduğu için çıkarıldı: örnek görüntüde doğru seviye 7 iken gray-world 5, hiç düzeltme yapmamak ise 6 buldu. Yani gray-world sonucu düzeltmek yerine bozuyordu.

`isik_duzelt` bir fonksiyon olarak yazıldı, çünkü 6. hücredeki testte de kullanılıyor. Orijinal görüntü (`goruntu`) değişmez; sonuç `goruntu_duzeltilmis` değişkenine yazılır. Düzeltmenin işe yaradığı 6. hücredeki test tablosunda sayıyla görülür.

**Bilinen sınır:** A4 kutusu yanlış yazılırsa (ör. sol > sağ) kağıt bölgesi boş kalır, görüntü kararır ve sonuç seviye 1 çıkar; ekranda yalnızca NumPy'nin İngilizce uyarıları görünür. Kodu kısa tutmak için bu durum ayrıca kontrol edilmiyor.

---

## 4. Saç rengini ölç ve seviyesini bul
- **Neden Lab?** RGB'de iki rengin sayısal farkı, gözün gördüğü farka benzemez. Lab uzayında **L** açıklık (0 = siyah, 100 = beyaz), **a** yeşil-kırmızı, **b** mavi-sarı eksenidir ve iki renk arasındaki uzaklık gözün algısına daha yakındır.
- **Lab'a doğru çevirme:** OpenCV'ye 0-255 tam sayı verilirse L'yi de 0-255'e sıkıştırır. Renkler 0-1 aralığında ondalık (`float32`) verilirse gerçek Lab verir (L: 0-100).
- **Neden medyan?** Ortalama, parlama (beyazımsı yansıma) ve gölge (çok koyu) piksellerinden etkilenir; medyan (ortadaki değer) bu uç piksellerden çok az etkilenir. Medyan her kanal (L, a, b) için ayrı alınır.
- **Parlama temizliği neden yok?** Önceki sürümde en parlak %5 ve en koyu %5 piksel ölçümden atılıyordu. Gerçek fotoğraflarla yapılan testte bunun sonucu **hiç değiştirmediği** görüldü: iki uçtan eşit sayıda piksel atmak medyanı yerinden oynatmaz. Bu yüzden çıkarıldı; işi medyan tek başına yapıyor.
- **Seviye:** Ölçülen renk, 10 referans renkten Lab'da **en yakın** olanın seviyesine eşlenir. Referans renkler (RGB): 1 siyah (12, 10, 10), 2 çok koyu kahve (35, 25, 20), 3 koyu kahve (60, 40, 28), 4 kahve (90, 60, 40), 5 açık kahve (120, 85, 55), 6 koyu kumral (150, 110, 70), 7 kumral (175, 135, 85), 8 açık kumral (200, 160, 105), 9 koyu sarı (220, 185, 125), 10 açık sarı (240, 215, 160).

**Önemli:** Bu seviye tablosu bu proje için seçilmiş yaklaşık bir kabuldür; herhangi bir boya markasının resmi standardı değildir.

Saç bölgesi otomatik bulunmaz; kullanıcının verdiği kutu kullanılır (basit ve açıklanabilir). `rengi_olc` fonksiyon olarak yazıldı, çünkü 5. ve 6. hücrelerde de kullanılıyor.

---

## 5. Boya ile karşılaştırma
`BOYA_RENGI` aynı yöntemle Lab'a çevrilir ve seviyesi bulunur. İki sayı hesaplanır:
- **Seviye farkı:** boya seviyesi eksi saç seviyesi. Artı ise boya saçtan daha açıktır, eksi ise daha koyudur.
- **ΔE (CIE76):** Lab uzayında iki renk arasındaki düz çizgi uzaklığı. Yaklaşık olarak 2'nin altı zor fark edilir, 10'un üstü açıkça farklı iki renktir.
- Seviye farkı 0 ama ΔE büyükse iki renk aynı açıklıkta ama **tonları farklıdır** (örneğin boya daha turuncu, saç daha küllü).

Program boyanın saçta gerçekte nasıl görüneceğini (kimya, saçın yapısı, bekleme süresi) tahmin etmez; yalnızca iki rengi karşılaştırır.

---

## 6. Sentetik test (fotoğraf gerekmez)
Program, renkleri **bilinen** yapay görüntülerle denenir.

Seviye tablosundaki 10 rengin her biriyle düz bir "saç" görüntüsü üretilir; sağ üst köşeye beyaz kağıt konur. Görüntüye 4 farklı ışık uygulanır ("normal" satırında ışık bozulması yoktur). Her ışıkta ölçüm iki kez yapılır: ışık düzeltmesi **kapalı** ve **açık** (beyaz kağıtla). Her ışık için 10 rengin kaçının seviyesinin tam doğru bulunduğu yazılır.
- Işık kanal çarpanları 1'den büyük seçilmedi, çünkü 255 olan kağıt 255'in üstüne çıkamaz (kırpılır) ve düzeltme bozulur. Gerçek fotoğrafta da kağıdın "patlamaması" gerekir.

Sonuç (gerçek çıktı): normal 10/10 → 10/10, sarı 8/10 → 10/10, mavi 3/10 → 10/10, loş 1/10 → 10/10 (düzeltme kapalı → açık).

**RGB / HSV / Lab karşılaştırma testi yapılmadı:** Kodu belirgin biçimde uzatacağı için atlandı. Lab seçiminin gerekçesi 4. hücrede açıklandı.

**Hatalı girdi denemeleri (elle yapıldı):** olmayan dosya, boş dosya, bozuk dosya (`ornek/bozuk_dosya.jpg`) ve klasör yolu için uyarı verilip örnek görüntüye geçildi; geçersiz saç kutusu için uyarı verilip varsayılan kutu kullanıldı; tamamen siyah fotoğrafta program çökmedi (seviye 1 buldu).

**Önemli:** Bu test programın **mantığını** doğrular (yöntem doğru mu çalışıyor?). Gerçek fotoğraflardaki başarıyı göstermez: gerçek saçta kamera otomatik ayarları, gölge, parlama ve tel yapısı vardır.

---

## Gerçek fotoğraf denemesi (18 Aralık 2026)
Aynı kişinin siyah/çok koyu saçıyla, aynı odada floresan ışık altında 3 fotoğraf:

| Fotoğraf | Beyaz referans | L (açıklık) | Seviye |
|---|---|---|---|
| Tepeden çekim 1 | yok / yer fayansı | 28.8 / 31.5 | 3 / 3 |
| Tepeden çekim 2 | yok / yer fayansı | 29.1 / 31.2 | 3 / 3 |
| Selfie (alnın üstündeki saç) | yok / beyaz duvar | 5.7 / 6.7 | 1 / 1 |

- Aynı koşulda çekilen iki fotoğraf neredeyse aynı sonucu verdi (tutarlı).
- Tepeden çekimde tavan lambası saçın üstüne doğrudan vurduğu için saç parlak, mavimsi gri görünüyor ve sonuç 2 seviye açık çıkıyor. Selfie'deki sonuç (1) gözle görülen renge uyuyor.
- Öneri: saçı önden veya yandan, tepeden gelen ışığın doğrudan vurmadığı bir yerde çek.
