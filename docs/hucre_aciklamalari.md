# Hücre açıklamaları

Notebook'ta yalnızca kod var (9 hücre, 362 satır). Her satırın tek cümlelik açıklaması: `docs/satir_aciklama.md`. Her hücrenin ne yaptığı ve neden öyle yapıldığı burada; rapor ve sunum hazırlarken kullanılacak.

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
- `FOTOGRAF`: analiz edilecek fotoğrafın yolu. Varsayılan değer `fotograflar/foto.jpg`'dir: fotoğraf bu adla klasöre konursa hiçbir satır değiştirilmeden analiz edilir. Dosya yoksa program bir not yazıp örnek görüntüyle (`ornek/ornek_sac.png`) devam eder; dosya var ama bozuksa uyarı verir. Böylece notebook fotoğrafsız da çalışır.
- `A4_KUTUSU`: fotoğraftaki beyaz kağıdın (veya beyaz bir duvarın, tişörtün) yeri: `(sol, üst, sağ, alt)`, 0-1 **oran** (0 = sol/üst kenar, 1 = sağ/alt kenar; fotoğrafın boyutu fark etmez). Yoksa `None` → ışık düzeltmesi yapılmaz.
- `SAC_KUTUSU`: yalnızca model saç **bulamazsa** kullanılacak, elle verilen saç bölgesi (aynı biçimde). `None` ise saç bulunamadığında analiz durur ve kullanıcı uyarılır.
- `BOYA_RENGI`: hedef renk. Türkçe adla (`"yeşil"`, `"açık sarı"`, `"kızıl"`...) ya da RGB sayılarıyla (`(180, 120, 60)`) yazılır. Adlar ve yaklaşık RGB değerleri `RENK_ADLARI` tablosunda (26 renk); büyük/küçük harf ve Türkçe karakter fark etmez (`"YEŞİL"` = `"yesil"`). Tabloda olmayan ad yazılırsa uyarı verilip karamel kullanılır.
- `BOYA_GORSELI`: hedef renk için bir görsel (boya kutusu, renk kartelası, saçlı model fotoğrafı). Verilirse `BOYA_RENGI` yerine kullanılır.
- `ONCEDEN_BOYALI`: saç daha önce boyandıysa `True`. Fotoğraftan anlaşılamadığı için kullanıcı belirtir; olası sonuç açıklamasını değiştirir.
- Sabitler: `MODEL` (saç bölütleme modeli), `MIN_SAC_PIKSELI` (ölçülecek saç bundan azsa "saç bulunamadı"), `ORNEK_FOTOGRAF`, `ORNEK_SAC_KUTUSU`, `ORNEK_A4_KUTUSU` (örnek görüntüye özel hazır kutular; kullanıcının ayarlarına karışmaz).

---

## 2. Fotoğrafı yükle
- `kutu_gecerli_mi`: bir kutunun oranlarının 0-1 arasında ve sol < sağ, üst < alt olup olmadığını kontrol eden küçük yardımcı fonksiyon (A4 ve saç kutusu için ortak).
- Fotoğraf `cv2.imread` ile okunur (telefonun döndürme bilgisi/EXIF otomatik uygulanır). Okunamazsa (dosya yok, boş, bozuk veya desteklenmeyen biçim) program durmaz: uyarı yazar ve örnek görüntüyle devam eder. Örnek görüntü kullanılıyorsa onun hazır saç ve kağıt kutuları devreye girer.
- **Not:** `cv2.imread` Windows'ta Türkçe karakterli yolları okuyamadığı için fotoğraf `resim_oku` ile okunur: dosya `np.fromfile` ile bayt olarak alınıp `cv2.imdecode` ile çözülür. Böylece `saç.jpg` veya `Masaüstü` içeren yollar da çalışır. `BOYA_RENGI` 0-255 arası üç sayı değilse uyarı verilip varsayılan renk kullanılır. iPhone'un HEIC biçimi okunamaz.
- **Siyah-beyaz fotoğraf kontrolü:** üç renk kanalı birebir aynıysa fotoğraf siyah-beyazdır; saçın tonu ölçülemeyeceği için uyarı verilir.
- **A4 kutusu kontrolü:** geçersizse uyarı verilir ve ışık düzeltmesi yapılmaz (yanlış kutu görüntüyü bozmasın).

---

## 3. Saç maskesi (yalnızca saç pikselleri)
Hocanın şartı: sistem fotoğraftaki kişinin **yalnızca saçını** analiz etmeli; kaş, kirpik, göz, ten, sakal, giysi ve arka plan sonuca karışmamalı. Saç, kaş ve kazak aynı renkte (ör. hepsi siyah) olsa bile. Ve bu, sadece selfie'de değil, **rastgele herhangi bir kişi fotoğrafında** çalışmalı.

**Neden renge bakarak ayıramayız?** Siyah saç, siyah kaş ve siyah kazak renk olarak aynıdır; eşikleme veya renk kümeleme bunları ayırt edemez. İlk sürümde saç bölgesi elle verilen dikdörtgen kutuydu; aynı selfie'de kutunun yerine göre sonuç seviye 1 ile 6 arasında değişti (kutu yüzü kapsarsa ten rengi ölçülüyordu).

**Çözüm:** Google MediaPipe'ın hazır, eğitilmiş "Selfie Multiclass" bölütleme modeli. Model renge değil **şekle ve konuma** bakarak her pikseli 6 sınıftan birine ayırır: 0 arka plan, 1 saç, 2 vücut derisi, 3 yüz derisi (kaş, göz, sakal dahil), 4 giysi, 5 diğer (kulaklık, gözlük gibi aksesuarlar). Model bilgileri ve lisansı (Apache 2.0): `modeller/README.md`.

`mediapipe` kurulu değilse veya model dosyası yoksa (`MEDIAPIPE_VAR`, `os.path.isfile`) model yüklenmez, `bolutleyici = None` kalır ve uyarı verilir; bu durumda `sac_maskesi_bul` boş bir maske döndürür ve program yalnızca elle verilen `SAC_KUTUSU` ile çalışır (hata vermeden). Model bir kez yüklenir ve bütün iş `sac_maskesi_bul(resim)` fonksiyonunda yapılır; aynı fonksiyon 6. hücrede (boya görselindeki modelin saçı) de kullanılır. Fonksiyon dört şey döndürür: ölçüm maskesi, saç maskesi, piksel sınıfları ve kişi sayısı.

**Adımlar:**
1. Model dosyası bayt olarak okunur (`open(..., "rb")`); böylece Türkçe karakterli klasör yollarında da çalışır.
2. Model fotoğrafı bölütler; sonuç her piksel için bir sınıf numarasıdır (`siniflar`).
3. Modelin saç olasılığı (`confidence_masks[1]`) %15'ten yüksek olan pikseller seçilir → **saç maskesi** (1 = saç, 0 = değil). Ten, yüz, giysi ve aksesuar sınıfındaki pikseller alınmaz (`siniflar < 2`). Düşük eşik, modelin emin olamadığı ince uçları da yakalar.
4. **Morfolojik açma** (`MORPH_OPEN`): maskedeki küçük, tek tük gürültü noktalarını siler. Çekirdek 3x3'tür; daha büyük çekirdek ince saç uçlarını da siliyordu.
5. **Birden fazla kişi:** yüz derisi parçaları sayılır (`connectedComponentsWithStats`). En büyük yüzün en az %10'u kadar olan parçalar ayrı kişi sayılır (daha küçük parçalar parlama/gölge yüzünden bölünmüş aynı yüzdür). Birden fazla kişi varsa saç maskesi bağlantılı parçalara bölünür ve yalnızca **ana kişinin (en büyük yüzün) yüzüne değen** saç parçaları tutulur; diğer kişilerin saçı ölçülmez.
6. **Ölçüm maskesi:** yalnızca sınıfı kesin olarak 1 (saç) olan pikseller alınır (`sac & (siniflar == 1)`), sonra **aşındırma** (`erode`, fotoğrafın kısa kenarının yaklaşık %3'ü) maskenin kenarlarını içeri çeker. Saç kenarındaki tek tek teller arka planla karışık renkte olduğu için ölçüme alınmaz.
7. **Saç var mı?** Ölçülecek saç `MIN_SAC_PIKSELI`'nden (500 piksel) azsa: `SAC_KUTUSU` verilmişse o kullanılır; verilmemişse "saç bulunamadı" denir ve analiz durur (`analiz_var = False`; sonraki hücreler hata vermeden atlanır). Saç fotoğrafın %0.5'inden azsa "sonuç güvenilir olmayabilir" uyarısı verilir.
8. **Aşırı parlaklık:** saç piksellerinin %10'undan fazlası beyaza doymuşsa (flaş, güçlü ışık) "sonuç açık çıkabilir" uyarısı verilir.

**Teknik kanıt:** Hücre, ölçüme giren piksellerden kaçının "yüz derisi (kaş, göz, sakal dahil)", "giysi" ve "arka plan" sınıfında olduğunu sayar ve yazar; model saç bulduğunda üçü de **0** çıkar. Ayrıca fotoğrafın yanına renkli kanıt görseli çizilir: yeşil = ölçülen saç, sarı = saç olarak bulunan ama ölçüme katılmayan kenar ve uçlar, turuncu = yüz, mavi = giysi.

---

## 4. Işık düzeltmesi (beyaz dengesi)
Sarı ampul altında saç daha sarı, gölgede daha mavi görünür. Bu hücre ışığın rengini azaltmak için her renk kanalını (R, G, B) ayrı bir sayıyla çarpar.

- **Beyaz kağıt varsa:** Kağıdın gerçekte beyaz olduğunu biliyoruz. Kağıdın fotoğraftaki ortalama rengi bulunur ve her kanal, kağıt (255, 255, 255) olacak şekilde ölçeklenir. Bu yöntem hem renk kaymasını hem de loş ışığı düzeltir.
- **Kağıdın yeri verilmediyse (`A4_KUTUSU = None`):** `beyaz_kagit_bul` kağıdı otomatik arar:
  1. Görüntü griye çevrilir; fotoğrafın en parlak bölgesinin (%99.5 yüzdelik) %85'inden açık pikseller kağıt adayıdır.
  2. Yalnızca "arka plan" ve "eşya" sınıfındaki pikseller alınır (saç, ten, yüz, giysi kağıt olamaz).
  3. Morfolojik açma küçük parlak noktaları siler; `findContours` parlak bölgelerin dış çizgilerini bulur.
  4. Büyükten küçüğe her bölge için: fotoğrafın %1'inden küçükse durulur; resmin kenarına değiyorsa (duvar/fon olabilir) atlanır; `approxPolyDP` ile çizgi köşelere indirgenir; **4 köşeli** ve saran dikdörtgenin en az %80'ini dolduruyorsa kağıt kabul edilir.
  5. Kenarlardaki gölgeden kaçınmak için kağıdın içeriden %70'lik kısmı alınır.
- **Kağıt bulunamazsa:** Işık düzeltmesi yapılmaz, görüntü olduğu gibi ölçülür ve kullanıcıya kağıtla çekim önerilir. Kağıt beyaz duvar veya çok açık fon önündeyse arka planla birleştiği için bulunamaz; testlerde kağıt olmayan 7 fotoğrafın hiçbirinde yanlışlıkla kağıt bulunmadı.
- **Gray-world neden yok?** İlk sürümde kağıt yoksa **gray-world** ("fotoğrafın ortalaması gri olmalı" varsayımı) kullanılıyordu. Saç kareyi kapladığında bu varsayım yanlış olduğu için çıkarıldı: örnek görüntüde doğru seviye 7 iken gray-world 5, hiç düzeltme yapmamak ise 6 buldu. Yani gray-world sonucu düzeltmek yerine bozuyordu.

`isik_duzelt` bir fonksiyon olarak yazıldı, çünkü 9. hücredeki testte de kullanılıyor. Orijinal görüntü (`goruntu`) değişmez; sonuç `goruntu_duzeltilmis` değişkenine yazılır. Düzeltmenin işe yaradığı 9. hücredeki test tablosunda sayıyla görülür. Düzeltme yapılıp yapılmadığı `isik_duzeltildi` değişkeninde saklanır (rapor için). Hücre, düzeltme yapılıp yapılmadığını ekrana yazar.

**A4 kutusu yanlış yazılırsa** (ör. sol > sağ) 2. hücre bunu yakalar, uyarı verir ve ışık düzeltmesi yapılmaz.

---

## 5. Saç rengini ölç, seviyesini ve tonunu bul
Saç bulunamadıysa (`analiz_var = False`) bu hücre ve 6. hücre ölçüm yapmadan, açıklayıcı bir mesajla atlanır.

- **Neden Lab?** RGB'de iki rengin sayısal farkı, gözün gördüğü farka benzemez. Lab uzayında **L** açıklık (0 = siyah, 100 = beyaz), **a** yeşil-kırmızı, **b** mavi-sarı eksenidir ve iki renk arasındaki uzaklık gözün algısına daha yakındır.
- **Lab'a doğru çevirme:** OpenCV'ye 0-255 tam sayı verilirse L'yi de 0-255'e sıkıştırır. Renkler 0-1 aralığında ondalık (`float32`) verilirse gerçek Lab verir (L: 0-100).
- **Neden medyan?** Ortalama, parlama (beyazımsı yansıma) ve gölge (çok koyu) piksellerinden etkilenir; medyan (ortadaki değer) bu uç piksellerden çok az etkilenir. Medyan her kanal (L, a, b) için ayrı alınır.
- **Parlama temizliği neden yok?** Önceki sürümde en parlak %5 ve en koyu %5 piksel ölçümden atılıyordu. Gerçek fotoğraflarla yapılan testte bunun sonucu **hiç değiştirmediği** görüldü: iki uçtan eşit sayıda piksel atmak medyanı yerinden oynatmaz. Bu yüzden çıkarıldı; işi medyan tek başına yapıyor.
- **Seviye = açıklık:** Ölçülen rengin açıklığı (L), 10 referans renkten **açıklığı en yakın** olanın seviyesine eşlenir (`np.abs(SEVIYE_LAB[:, 0] - lab_medyan[0])`). İlk sürümde L, a, b birlikte kullanılıyordu; referans renkler kahverengi tonlarında olduğu için renksiz gri saç olduğundan 2 seviye koyu çıkıyordu (açık gri saç: 5 yerine artık 7). Doğal saçlarda sonuç değişmedi. Referans renkler (RGB): 1 siyah (12, 10, 10), 2 çok koyu kahve (35, 25, 20), 3 koyu kahve (60, 40, 28), 4 kahve (90, 60, 40), 5 açık kahve (120, 85, 55), 6 koyu kumral (150, 110, 70), 7 kumral (175, 135, 85), 8 açık kumral (200, 160, 105), 9 koyu sarı (220, 185, 125), 10 açık sarı (240, 215, 160).

**Önemli:** Bu seviye tablosu bu proje için seçilmiş yaklaşık bir kabuldür; herhangi bir boya markasının resmi standardı değildir.

- **Ton (`tonu_bul`):** Lab'ın a ve b değerlerinden iki sayı hesaplanır: **canlılık** C = √(a² + b²) (0 = gri, büyüdükçe canlı) ve **renk açısı** h = atan2(b, a) (yaklaşık 45° kızıl, 75° kahve/sarı, eksi değerler mavi/pembe). Kurallar sırayla denenir:
  1. L < 20 ve C < 12 → **siyah / çok koyu** (bu kadar koyu saçta ton ayırt edilemez).
  2. C < 8 ve L ≥ 45 → **gri / beyaz** (renksiz, açık).
  3. C ≥ 20 ve açı doğal saç aralığının (15°-100°) dışında → **fantezi** (pembe/mor, mavi/mor, yeşil/turkuaz).
  4. a ≥ 20 ve açı ≤ 60° → **kızıl / bakır**.
  5. Canlılık, aynı seviyedeki doğal saç renginin %60'ından az → **küllü / soğuk**; %130'undan fazla → **altın / sıcak**.
  6. Hiçbiri değilse → **doğal**.

  Eşikler, seviye tablosundaki renklerin ve örnek saç renklerinin (gri, beyaz, kızıl, bakır, küllü sarı, altın sarı, pembe, mavi) Lab değerleri ölçülerek seçildi; tablodaki 10 doğal rengin hepsi "doğal" veya "siyah" çıkar.

- **Seviye aralığı:** Beyaz referans yoksa ışık belirsizliği yüzünden seviye ±1 aralıkla yazılır (ör. "5 (beyaz referans yok: muhtemelen 4-6)"). 7 test fotoğrafının 7'sinde gözle tahmin edilen seviye bu aralıkta kaldı. Otomatik beyaz referans ve daha yüksek açıklık yüzdeliği denendi; tutarlı iyileşme sağlamadığı için eklenmedi (ayrıntı README'de).

- **Tepeden ışık parlaması kontrolü:** Tepe lambası saçın üstünü parlatıp saçı olduğundan açık ve gri gösterir. İki belirtiye bakılır: (1) saç orta açıklıkta (20 ≤ L < 45) ama renksiz (canlılık < 8) — doğal siyah/kahve saç bu açıklıkta sıcak tondadır (alt sınır önce 15'ti; L = 15.7 ölçülen doğal koyu saçlı bir fotoğrafta yanlış alarm verdiği için 20'ye çıkarıldı, parlamalı örnekler L = 22-29); (2) saçın üst üçte birinin açıklığı alt üçte birinden 8'den fazla (gri/beyaz saç hariç; beyaz saçın üstü doğal olarak da açık görünebilir). Saç piksellerinin satır numaraları `np.nonzero(olcum_maskesi)[0]` ile alınır; üst ve alt üçte bir `np.percentile` ile ayrılır. Şüphe varsa kullanıcıdan fotoğrafı önden gelen yumuşak ışıkta, flaşsız tekrar çekmesi istenir; uyarı analiz raporuna da yazılır. Kontrol parlamayı düzeltmez, yalnızca uyarır.
- **Dip / uç farkı:** Aynı üst ve alt üçte birlik bölgelerin seviyesi ayrıca ölçülür (`rengi_olc`). Aralarında 2 veya daha fazla seviye fark varsa (ve parlama şüphesi yoksa) "renk eşit dağılmamış: uzamış dip, ombre veya güneşte açılma olabilir" notu yazılır ve rapora eklenir. Ana seviye yine tüm saçın ortancasıdır. Test: 8 gerçek fotoğraftan yalnızca uzun siyah saçta (üst 1, uçlar 3) not çıktı; örnek sentetik görüntüde de (üst 4, alt 7) çıkıyor.

Ölçüme yalnızca 3. hücredeki saç maskesinin pikselleri girer (`goruntu_duzeltilmis[olcum_maskesi]`). `rengi_olc` ve `tonu_bul` fonksiyon olarak yazıldı, çünkü sonraki hücrelerde de kullanılıyor.

---

## 6. Hedef boya ile karşılaştırma ve olası sonuç
**Hedef rengi bulma (`boya_rengini_bul`).** `BOYA_GORSELI` verilmediyse hedef renk `BOYA_RENGI`'dir. Verildiyse görsel okunur ve 3. hücredeki `sac_maskesi_bul` ile işlenir:
- Görselde saçlı bir model varsa (boya kutularının çoğunda olduğu gibi) **modelin saçı** ölçülür.
- Yoksa (renk kartı, kartela) görselin ortadaki yarısı alınır; **beyaz zemin** (her kanalı 235'ten açık pikseller), **ten, yüz ve giysi** pikselleri atılır; kalan renk ölçülür.
- Görsel okunamazsa uyarı verilir ve `BOYA_RENGI` kullanılır.

Hedef rengin seviyesi ve tonu 5. hücredeki fonksiyonlarla bulunur. Sonra:
- **Seviye farkı:** hedef seviye eksi saç seviyesi. Artı ise hedef saçtan daha açıktır.
- **ΔE (CIE76):** Lab uzayında iki renk arasındaki düz çizgi uzaklığı. Yaklaşık olarak 2'nin altı zor fark edilir, 10'un üstü açıkça farklı iki renktir. Seviye farkı 0 ama ΔE büyükse fark **tondadır**.

**Olası sonuç (`boyama_yorumu`).** Kuaförlerin kullandığı genel kurallar sırayla uygulanır ve "yaklaşık beklenen seviye" ile açıklama cümleleri döner:

| Durum | Açıklama | Beklenen seviye |
|---|---|---|
| Hedef fantezi renk ve saç 8. seviyeden koyu | Fantezi renkler koyu saçta görünmez; önce 8-10. seviyeye açmak gerekir | Saç seviyesi |
| Fark ≤ 0 (koyulaştırma) | Boyayla genellikle tek seferde olur; fark ≤ -3 ise "beklenenden koyu ve düz görünebilir" uyarısı | Hedef |
| Açmak gerekiyor ve saç önceden boyalı | Boya eski boyayı açmaz; önce renk açıcı / boya sökücü gerekir | Saç seviyesi (yalnızca ton değişir) |
| Fark 1-2 | Kalıcı boyalar genellikle 1-2 seviye açabilir | Hedef |
| Fark 3-4 | Yüksek açıcı (high-lift) boya gerekir | Saç + 3 |
| Fark ≥ 5 | Boya tek başına kapatamaz; önce açıcı (dekolorasyon), birden fazla seans olabilir | Saç + 3 |

Ek olarak: saç açılıyorsa, açıldığı seviyede ortaya çıkan **doğal alt ton** (`ALT_PIGMENT`: koyu seviyelerde kırmızı, ortada turuncu, açıkta sarı) yazılır; saç gri/beyazsa "beyaz kapatma" özellikli boya önerilir. Her zaman "bu bir tahmindir" notu eklenir.

---

## 7. Renk önizlemesi (yalnızca saç)
`saci_boya` fonksiyonu fotoğrafın yalnızca saçını hedef renge boyar:
1. Görüntü Lab'a çevrilir.
2. Her pikselin yeni rengi = **hedef renk + pikselin, saçın tipik renginden farkı**. Böylece saçın açık-koyu telleri, parlaklıkları ve dokusu korunur; yalnızca genel renk değişir. Açıklık farkları hedef açıklığa göre ölçeklenir (açık renkte parlak-koyu farkı da büyür; 0.4-1.6 kat arasında sınırlı). **Doğal görünüm:** aşırı parlak tellerin açıklığı yumuşatılır (`np.tanh`, hedeften en fazla 30 birim açık), gölgedeki tellerin rengi gerçek saçtaki gibi soluklaştırılır; böylece koyu saç açılırken metal gibi parlamaz. **Kenar düzeltmesi:** saç kenarına yakın piksellerde bu fark azaltılır (`cv2.distanceTransform` ile her pikselin kenara uzaklığı ölçülür; kenarda 0, birkaç piksel içeride 1). Önceki sürümde kenardaki ten/arka plan karışımı pikseller çok açılıp saçın çevresinde parlak bir hâle oluşturuyordu; şimdi kenar pikselleri düz hedef rengini alır.
3. **Ağırlık maskesi:** saç maskesi birkaç piksel genişletilir (`cv2.dilate`; kenarda eski renkte tel kalıntısı kalmasın) ve Gauss bulanıklığıyla yumuşatılır (saç kenarı doğal geçsin); sonra vücut derisi, yüz (kaş, göz, sakal dahil), giysi ve aksesuar piksellerinin ve açıklığı saçtan 30'dan fazla farklı arka plan piksellerinin (uçların arasından görünen fon) ağırlığı **sıfırlanır** (`degismez`). Yani bu pikseller hiçbir koşulda değişmez.
4. Sonuç = eski renk × (1 − ağırlık) + yeni renk × ağırlık.

Önizleme **olası sonuca** göre yapılır (6. hücredeki beklenen seviyeye göre: hedefe ulaşılabiliyorsa hedef renk; saç açılamıyorsa aynı açıklıkta hedefin tonu; kısmen açılıyorsa beklenen seviyenin doğal rengi). Görsel ayrıca çizilmez; 8. hücredeki analiz raporunda yüklenen fotoğrafın yanında gösterilir (aynı görseli iki kez çizmemek için). Hücre, önizlemede rengi değişen yüz ve giysi pikseli sayısını yazar; tüm testlerde 0 çıktı.

---

## 8. Analiz raporu
Tüm sonuçları tek bir görselde toplar:
- **Üstte yan yana:** solda yüklenen fotoğraf, sağda program çıktısı (saç olası sonuca boyanmış hali). Saç bulunamadıysa sağda bölütleme kanıt görseli gösterilir.
- **Altta solda renk kareleri:** şu anki saç, hedef renk, olası sonuç. `lab_rgb` fonksiyonu tek bir Lab rengini ekranda gösterilebilecek RGB'ye çevirir.
- **Altta sağda analiz satırları:** seviye (aralıklı), ton, saç bölgesinin oranı, ölçüme giren yüz ve giysi pikseli, ışık düzeltmesi yapıldı mı, kişi sayısı, hedef renk ve kaynağı, fark ve ΔE, olası sonuç ve açıklamaları (`textwrap` ile satırlara bölünür).
- Görsel `ciktilar/<fotoğraf adı>_analiz.png` olarak kaydedilir (`os.makedirs` klasörü yoksa oluşturur). Bu klasör GitHub'a gönderilmez, çünkü kişisel fotoğraf içerebilir.

Yerleşim `fig.add_axes([sol, alt, genişlik, yükseklik])` ile 0-1 oranlarında elle verilir: iki görsel üstte, yazı alanı altta.

---

## 9. Sentetik test (fotoğraf gerekmez)
Program, renkleri **bilinen** yapay görüntülerle denenir.

Seviye tablosundaki 10 rengin her biriyle düz bir "saç" görüntüsü üretilir; sağ üst köşeye beyaz kağıt konur. Görüntüye 4 farklı ışık uygulanır ("normal" satırında ışık bozulması yoktur). Her ışıkta ölçüm iki kez yapılır: ışık düzeltmesi **kapalı** ve **açık** (beyaz kağıtla). Her ışık için 10 rengin kaçının seviyesinin tam doğru bulunduğu yazılır.
- Işık kanal çarpanları 1'den büyük seçilmedi, çünkü 255 olan kağıt 255'in üstüne çıkamaz (kırpılır) ve düzeltme bozulur. Gerçek fotoğrafta da kağıdın "patlamaması" gerekir.

Sonuç (gerçek çıktı): normal 10/10 → 10/10, sarı 8/10 → 10/10, mavi 4/10 → 10/10, loş 1/10 → 10/10 (düzeltme kapalı → açık).

**RGB / HSV / Lab karşılaştırma testi yapılmadı:** Kodu belirgin biçimde uzatacağı için atlandı. Lab seçiminin gerekçesi 5. hücrede açıklandı.

**Hatalı girdi denemeleri (elle yapıldı):** olmayan dosya, boş dosya, bozuk dosya (`ornek/bozuk_dosya.jpg`) ve klasör yolu için uyarı verilip örnek görüntüye geçildi; geçersiz saç kutusu için uyarı verilip varsayılan kutu kullanıldı; tamamen siyah fotoğrafta program çökmedi (seviye 1 buldu).

**Önemli:** Bu test programın **mantığını** doğrular (yöntem doğru mu çalışıyor?). Gerçek fotoğraflardaki başarıyı göstermez: gerçek saçta kamera otomatik ayarları, gölge, parlama ve tel yapısı vardır.

---

## Kaldırılan: toplu test hücresi
Geliştirme sırasında 10. hücre `fotograflar/` klasöründeki tüm fotoğrafları tek seferde analiz edip tablo ve görsel kartlar gösteriyordu. README'deki gerçek fotoğraf test sonuçları bu hücreyle ölçüldü. Hocanın indirdiği projede `fotograflar/` klasörü boş geldiği için (kişi fotoğrafları GitHub'a konmaz) ve kodu sade tutmak için son sürümden kaldırıldı; her fotoğraf `FOTOGRAF` satırı değiştirilerek tek tek denenebilir.

---

## Test sonuçları
Tüm test sonuçları (sentetik test, gerçek fotoğraflar, zor durumlar, olası sonuç örnekleri) README'nin "Test sonuçları" bölümündedir. Geliştirme sırasında yapılan bazı ölçümler:

- **Elle kutu ile ölçümün sorunu (ilk sürüm):** aynı selfie'de kutu yalnızca saçı kapsarsa seviye 1, alnı ve kaşları kapsarsa 6, yüzü kapsarsa 5 çıktı. Bu, saç maskesine geçilmesinin nedenidir.
- **Bölge bazında kontrol (selfie):** kaşların, gözlerin ve sakal-bıyığın %100'ü "yüz derisi", siyah kulaklık "aksesuar", kazak "giysi" sınıfına girdi; bu bölgelerde saç sayılan piksel %0.0.
- **Tepeden saç fotoğrafı:** maske doğru (saç), ancak tavan lambasının parlaması siyah saçı seviye 3 gösterdi; aynı koşulda çekilen iki fotoğraf neredeyse aynı sonucu verdi (L = 28.8 ve 29.1, tutarlı).
- **Zor durumlar:** iki kişi, küçük, siyah-beyaz, aşırı parlak, saçı görünmeyen, insan olmayan fotoğraf, geçersiz kutu ve bozuk dosya; hiçbirinde program çökmedi (ayrıntı README'de).
- **Yapay olarak boyanmış saç:** selfie'deki saç bilgisayarda açık kahve, kumral, sarı, kızıl, gri ve pembeye boyandığında model bu saçı "aksesuar" sınıfına koydu (yalnızca koyu kahve "saç" kaldı). Gerçek açık kumral/sarı saçlı fotoğrafta ise saç doğru bulundu. Sonradan kızıl, gri, beyaz, çok açık sarı ve belden uzun saçlı gerçek fotoğraflar da test edildi; hepsinde saç doğru bulundu (README, Test sonuçları).
