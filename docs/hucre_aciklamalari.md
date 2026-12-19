# Hücre açıklamaları

Notebook'ta yalnızca kod var (7 hücre, 148 satır). Her hücrenin ne yaptığı ve neden öyle yapıldığı burada; rapor ve sunum hazırlarken kullanılacak.

---

# Saç Rengi Ölçer

**Amaç:** Herhangi bir kişinin fotoğrafından (selfie, portre, saç fotoğrafı) **yalnızca saçı** ayırıp saçın rengini ve seviyesini (1-10) ölçmek, seçilen boya rengiyle karşılaştırıp aradaki farkı sayıyla göstermek.

**Not:** Bu bir ölçüm aracıdır; boyanın saçta gerçekte nasıl görüneceğini garanti etmez.

**Nasıl kullanılır:**
1. Fotoğrafı `fotograflar` klasörüne koy.
2. Birinci hücrede `FOTOGRAF` satırına adını yaz (beyaz kağıt/duvar varsa `A4_KUTUSU`, boya rengi için `BOYA_RENGI`).
3. Hücreleri sırayla çalıştır (Run All). Saç otomatik bulunur.

**Gerekli paketler:** `pip install opencv-python numpy matplotlib mediapipe`

---

## 1. Ayarlar
Burası projenin tek değiştirilecek yeri. Fotoğraf değişince sadece bu hücreyi düzenle.
- `FOTOGRAF`: analiz edilecek fotoğrafın yolu. Varsayılan değer örnek görüntüdür (`ornek/ornek_sac.png`), böylece notebook fotoğrafsız da çalışır.
- `A4_KUTUSU`: fotoğraftaki beyaz kağıdın (veya beyaz bir duvarın, tişörtün) yeri: `(sol, üst, sağ, alt)`, 0-1 **oran** (0 = sol/üst kenar, 1 = sağ/alt kenar; fotoğrafın boyutu fark etmez). Yoksa `None` → ışık düzeltmesi yapılmaz.
- `SAC_KUTUSU`: yalnızca model saç **bulamazsa** kullanılacak, elle verilen saç bölgesi (aynı biçimde). `None` ise saç bulunamadığında analiz durur ve kullanıcı uyarılır.
- `BOYA_RENGI`: karşılaştırılacak boyanın RGB rengi.
- Sabitler: `MODEL` (saç bölütleme modeli), `MIN_SAC_PIKSELI` (ölçülecek saç bundan azsa "saç bulunamadı"), `ORNEK_FOTOGRAF`, `ORNEK_SAC_KUTUSU`, `ORNEK_A4_KUTUSU` (örnek görüntüye özel hazır kutular; kullanıcının ayarlarına karışmaz).

---

## 2. Fotoğrafı yükle
- `kutu_gecerli_mi`: bir kutunun oranlarının 0-1 arasında ve sol < sağ, üst < alt olup olmadığını kontrol eden küçük yardımcı fonksiyon (A4 ve saç kutusu için ortak).
- Fotoğraf `cv2.imread` ile okunur (telefonun döndürme bilgisi/EXIF otomatik uygulanır). Okunamazsa (dosya yok, boş, bozuk veya desteklenmeyen biçim) program durmaz: uyarı yazar ve örnek görüntüyle devam eder. Örnek görüntü kullanılıyorsa onun hazır saç ve kağıt kutuları devreye girer.
- **Not:** OpenCV, Windows'ta Türkçe karakter içeren tam yolları (ör. `C:\Users\...\Masaüstü\sac.jpg`) okuyamaz; fotoğraf `fotograflar/` klasörüne konup göreli yolla verilmelidir. iPhone'un HEIC biçimi de okunamaz; fotoğraf JPG/PNG/WEBP olmalıdır.
- **Siyah-beyaz fotoğraf kontrolü:** üç renk kanalı birebir aynıysa fotoğraf siyah-beyazdır; saçın tonu ölçülemeyeceği için uyarı verilir.
- **A4 kutusu kontrolü:** geçersizse uyarı verilir ve ışık düzeltmesi yapılmaz (yanlış kutu görüntüyü bozmasın).

---

## 3. Saç maskesi (yalnızca saç pikselleri)
Hocanın şartı: sistem fotoğraftaki kişinin **yalnızca saçını** analiz etmeli; kaş, kirpik, göz, ten, sakal, giysi ve arka plan sonuca karışmamalı. Saç, kaş ve kazak aynı renkte (ör. hepsi siyah) olsa bile. Ve bu, sadece selfie'de değil, **rastgele herhangi bir kişi fotoğrafında** çalışmalı.

**Neden renge bakarak ayıramayız?** Siyah saç, siyah kaş ve siyah kazak renk olarak aynıdır; eşikleme veya renk kümeleme bunları ayırt edemez. İlk sürümde saç bölgesi elle verilen dikdörtgen kutuydu; aynı selfie'de kutunun yerine göre sonuç seviye 1 ile 6 arasında değişti (kutu yüzü kapsarsa ten rengi ölçülüyordu).

**Çözüm:** Google MediaPipe'ın hazır, eğitilmiş "Selfie Multiclass" bölütleme modeli. Model renge değil **şekle ve konuma** bakarak her pikseli 6 sınıftan birine ayırır: 0 arka plan, 1 saç, 2 vücut derisi, 3 yüz derisi (kaş, göz, sakal dahil), 4 giysi, 5 diğer (kulaklık, gözlük gibi aksesuarlar). Model bilgileri ve lisansı (Apache 2.0): `modeller/README.md`.

**Adımlar:**
1. Model dosyası bayt olarak okunur (`open(..., "rb")`); böylece Türkçe karakterli klasör yollarında da çalışır.
2. Model fotoğrafı bölütler; sonuç her piksel için bir sınıf numarasıdır (`siniflar`).
3. Yalnızca sınıfı 1 (saç) olan pikseller seçilir → **saç maskesi** (1 = saç, 0 = değil).
4. **Morfolojik açma** (`MORPH_OPEN`): maskedeki küçük, tek tük gürültü noktalarını siler. Çekirdek boyutu fotoğrafın kısa kenarının %1'idir; böylece küçük ve büyük fotoğraflarda aynı oranda temizlik yapılır.
5. **Birden fazla kişi:** yüz derisi parçaları sayılır (`connectedComponentsWithStats`). En büyük yüzün en az %10'u kadar olan parçalar ayrı kişi sayılır (daha küçük parçalar parlama/gölge yüzünden bölünmüş aynı yüzdür). Birden fazla kişi varsa saç maskesi bağlantılı parçalara bölünür ve yalnızca **ana kişinin (en büyük yüzün) yüzüne değen** saç parçaları tutulur; diğer kişilerin saçı ölçülmez.
6. **Aşındırma** (`erode`, çekirdeğin 3 katı): maskenin kenarlarını içeri çeker. Saç kenarındaki tek tek teller arka planla karışık renkte olduğu için ölçüme alınmaz.
7. **Saç var mı?** Ölçülecek saç `MIN_SAC_PIKSELI`'nden (500 piksel) azsa: `SAC_KUTUSU` verilmişse o kullanılır; verilmemişse "saç bulunamadı" denir ve analiz durur (`analiz_var = False`; sonraki hücreler hata vermeden atlanır). Saç fotoğrafın %1'inden azsa "sonuç güvenilir olmayabilir" uyarısı verilir.
8. **Aşırı parlaklık:** saç piksellerinin %10'undan fazlası beyaza doymuşsa (flaş, güçlü ışık) "sonuç açık çıkabilir" uyarısı verilir.

**Teknik kanıt:** Hücre, ölçüme giren piksellerden kaçının "yüz derisi (kaş, göz, sakal dahil)", "giysi" ve "arka plan" sınıfında olduğunu sayar ve yazar; model saç bulduğunda üçü de **0** çıkar. Ayrıca fotoğrafın yanına renkli kanıt görseli çizilir: yeşil = ölçülen saç, turuncu = yüz, mavi = giysi.

---

## 4. Işık düzeltmesi (beyaz dengesi)
Sarı ampul altında saç daha sarı, gölgede daha mavi görünür. Bu hücre ışığın rengini azaltmak için her renk kanalını (R, G, B) ayrı bir sayıyla çarpar.

- **Beyaz kağıt varsa:** Kağıdın gerçekte beyaz olduğunu biliyoruz. Kağıdın fotoğraftaki ortalama rengi bulunur ve her kanal, kağıt (255, 255, 255) olacak şekilde ölçeklenir. Bu yöntem hem renk kaymasını hem de loş ışığı düzeltir.
- **Kağıt yoksa (`A4_KUTUSU = None`):** Işık düzeltmesi yapılmaz, görüntü olduğu gibi ölçülür.
- **Gray-world neden yok?** İlk sürümde kağıt yoksa **gray-world** ("fotoğrafın ortalaması gri olmalı" varsayımı) kullanılıyordu. Saç kareyi kapladığında bu varsayım yanlış olduğu için çıkarıldı: örnek görüntüde doğru seviye 7 iken gray-world 5, hiç düzeltme yapmamak ise 6 buldu. Yani gray-world sonucu düzeltmek yerine bozuyordu.

`isik_duzelt` bir fonksiyon olarak yazıldı, çünkü 7. hücredeki testte de kullanılıyor. Orijinal görüntü (`goruntu`) değişmez; sonuç `goruntu_duzeltilmis` değişkenine yazılır. Düzeltmenin işe yaradığı 7. hücredeki test tablosunda sayıyla görülür.

**Bilinen sınır:** A4 kutusu yanlış yazılırsa (ör. sol > sağ) kağıt bölgesi boş kalır, görüntü kararır ve sonuç seviye 1 çıkar; ekranda yalnızca NumPy'nin İngilizce uyarıları görünür. Kodu kısa tutmak için bu durum ayrıca kontrol edilmiyor.

---

## 5. Saç rengini ölç ve seviyesini bul
Saç bulunamadıysa (`analiz_var = False`) bu hücre ve 6. hücre ölçüm yapmadan, açıklayıcı bir mesajla atlanır.

- **Neden Lab?** RGB'de iki rengin sayısal farkı, gözün gördüğü farka benzemez. Lab uzayında **L** açıklık (0 = siyah, 100 = beyaz), **a** yeşil-kırmızı, **b** mavi-sarı eksenidir ve iki renk arasındaki uzaklık gözün algısına daha yakındır.
- **Lab'a doğru çevirme:** OpenCV'ye 0-255 tam sayı verilirse L'yi de 0-255'e sıkıştırır. Renkler 0-1 aralığında ondalık (`float32`) verilirse gerçek Lab verir (L: 0-100).
- **Neden medyan?** Ortalama, parlama (beyazımsı yansıma) ve gölge (çok koyu) piksellerinden etkilenir; medyan (ortadaki değer) bu uç piksellerden çok az etkilenir. Medyan her kanal (L, a, b) için ayrı alınır.
- **Parlama temizliği neden yok?** Önceki sürümde en parlak %5 ve en koyu %5 piksel ölçümden atılıyordu. Gerçek fotoğraflarla yapılan testte bunun sonucu **hiç değiştirmediği** görüldü: iki uçtan eşit sayıda piksel atmak medyanı yerinden oynatmaz. Bu yüzden çıkarıldı; işi medyan tek başına yapıyor.
- **Seviye:** Ölçülen renk, 10 referans renkten Lab'da **en yakın** olanın seviyesine eşlenir. Referans renkler (RGB): 1 siyah (12, 10, 10), 2 çok koyu kahve (35, 25, 20), 3 koyu kahve (60, 40, 28), 4 kahve (90, 60, 40), 5 açık kahve (120, 85, 55), 6 koyu kumral (150, 110, 70), 7 kumral (175, 135, 85), 8 açık kumral (200, 160, 105), 9 koyu sarı (220, 185, 125), 10 açık sarı (240, 215, 160).

**Önemli:** Bu seviye tablosu bu proje için seçilmiş yaklaşık bir kabuldür; herhangi bir boya markasının resmi standardı değildir.

Ölçüme yalnızca 3. hücredeki saç maskesinin pikselleri girer (`goruntu_duzeltilmis[olcum_maskesi]`). `rengi_olc` fonksiyon olarak yazıldı, çünkü 6. ve 7. hücrelerde de kullanılıyor.

---

## 6. Boya ile karşılaştırma
`BOYA_RENGI` aynı yöntemle Lab'a çevrilir ve seviyesi bulunur. İki sayı hesaplanır:
- **Seviye farkı:** boya seviyesi eksi saç seviyesi. Artı ise boya saçtan daha açıktır, eksi ise daha koyudur.
- **ΔE (CIE76):** Lab uzayında iki renk arasındaki düz çizgi uzaklığı. Yaklaşık olarak 2'nin altı zor fark edilir, 10'un üstü açıkça farklı iki renktir.
- Seviye farkı 0 ama ΔE büyükse iki renk aynı açıklıkta ama **tonları farklıdır** (örneğin boya daha turuncu, saç daha küllü).

Program boyanın saçta gerçekte nasıl görüneceğini (kimya, saçın yapısı, bekleme süresi) tahmin etmez; yalnızca iki rengi karşılaştırır.

---

## 7. Sentetik test (fotoğraf gerekmez)
Program, renkleri **bilinen** yapay görüntülerle denenir.

Seviye tablosundaki 10 rengin her biriyle düz bir "saç" görüntüsü üretilir; sağ üst köşeye beyaz kağıt konur. Görüntüye 4 farklı ışık uygulanır ("normal" satırında ışık bozulması yoktur). Her ışıkta ölçüm iki kez yapılır: ışık düzeltmesi **kapalı** ve **açık** (beyaz kağıtla). Her ışık için 10 rengin kaçının seviyesinin tam doğru bulunduğu yazılır.
- Işık kanal çarpanları 1'den büyük seçilmedi, çünkü 255 olan kağıt 255'in üstüne çıkamaz (kırpılır) ve düzeltme bozulur. Gerçek fotoğrafta da kağıdın "patlamaması" gerekir.

Sonuç (gerçek çıktı): normal 10/10 → 10/10, sarı 8/10 → 10/10, mavi 3/10 → 10/10, loş 1/10 → 10/10 (düzeltme kapalı → açık).

**RGB / HSV / Lab karşılaştırma testi yapılmadı:** Kodu belirgin biçimde uzatacağı için atlandı. Lab seçiminin gerekçesi 5. hücrede açıklandı.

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

## Saç maskesiyle gerçek fotoğraf denemesi (19 Aralık 2026)
Saç kutusuna hiç dokunulmadan (model saçı kendisi buldu):

| Fotoğraf | Bulunan saç (fotoğrafın %'si) | Ölçüme giren yüz derisi / giysi / arka plan pikseli | Seviye |
|---|---|---|---|
| Selfie (siyah saç, koyu kaş, siyah kulaklık, bej kazak) | %6.7 | 0 / 0 / 0 | 1 |
| Tepeden çekim 1 | %63.2 | 0 / 0 / 0 | 3 |
| Tepeden çekim 2 | %63.4 | 0 / 0 / 0 | 3 |
| Örnek sentetik görüntü (insan yok) | saç bulunamadı → yedek kutu | – | 7 |

Selfie'de bölge bazında kontrol: sol/sağ kaş, sol/sağ göz ve sakal-bıyık bölgelerinin %100'ü "yüz derisi", siyah kulaklık "diğer", kazak "giysi" sınıfına girdi; bu bölgelerde saç sayılan piksel oranı %0.0. Alnın üstündeki saç bölgesinin %99.8'i "saç" sınıfında.

Tepeden çekimlerde maske doğru (saç) ama sonuç 3: tavan lambasının saç üstündeki parlaması saçı olduğundan açık gösteriyor; bu bir ölçüm/ışık sınırıdır, maske sınırı değildir.

## Zor fotoğraf senaryoları (19 Aralık 2026)
Rastgele fotoğraflarda programın davranışı (hiçbirinde program çökmedi):

| Senaryo | Programın davranışı | Ölçüme giren yüz pikseli | Seviye |
|---|---|---|---|
| Selfie | Saç otomatik bulundu | 0 | 1 |
| Tepeden saç fotoğrafı (yüz yok) | Saç bulundu (%61) | 0 | 3 (lamba parlaması) |
| İki kişi yan yana | "2 kişi var" uyarısı; yalnızca büyük yüzün saçı ölçüldü (kanıt görselinde diğer kişinin saçı yeşil değil) | 0 | 1 |
| Küçük fotoğraf (300×400) | Saç bulundu | 0 | 1 |
| Siyah-beyaz fotoğraf | "Ton ölçülemez" uyarısı | 0 | 1 |
| Aşırı parlak (pozlama ×6) | "Saçın %12'si aşırı parlak" uyarısı | 0 | 2 |
| Saçın neredeyse görünmediği kırpılmış yüz | "Görünen saç çok az, güvenilir olmayabilir" uyarısı | 0 | 2 |
| İnsan olmayan fotoğraf | "Saç bulunamadı, analiz yapılamadı"; sonraki hücreler atlandı | – | – |
| Geçersiz A4 kutusu | Uyarı, ışık düzeltmesi yapılmadı | 0 | 1 |
| Bozuk / olmayan dosya | Uyarı, örnek görüntüye geçildi | – | 7 |

Not: İki kişi, küçük, siyah-beyaz, aşırı parlak ve kırpılmış senaryolar aynı selfie'den bilgisayarda üretildi; farklı saç renklerindeki (kahverengi, sarı, kızıl, gri) gerçek fotoğraflarla test henüz yapılmadı.

