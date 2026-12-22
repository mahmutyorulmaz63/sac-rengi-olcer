# Saç Rengi Ölçer

Bir kişinin fotoğrafından (selfie, portre veya saç fotoğrafı) **yalnızca saçı** ayırıp saçın rengini, seviyesini (1-10) ve tonunu ölçen; kullanıcının hedeflediği boya rengiyle karşılaştırıp olası boyama sonucunu açıklayan ve saçın yeni rengini önizleyen bir Python / Jupyter Notebook projesi.

> Bu proje bir **ölçüm ve önizleme** aracıdır. Boyama sonucu hakkındaki açıklamalar genel kurallara dayanan tahminlerdir; gerçek sonucu garanti etmez.

*Görüntü İşleme dersi final projesi.*

## Ne yapar?

1. Fotoğraftaki her pikseli hazır bir bölütleme modeliyle **saç / yüz / vücut derisi / giysi / arka plan / aksesuar** olarak ayırır ve yalnızca saç piksellerini kullanır. Kaşlar, kirpikler, gözler, sakal, ten, giysi ve arka plan ölçüme girmez; saç, kaş ve kazak aynı renkte (ör. hepsi siyah) olsa bile.
2. Varsa fotoğraftaki beyaz bir kağıda/duvara göre ışığın renk etkisini düzeltir.
3. Saçın rengini Lab renk uzayında ölçer; **seviyesini** (1 siyah – 10 açık sarı) ve **tonunu** (siyah, doğal, küllü, altın, kızıl/bakır, gri/beyaz, fantezi) bulur.
4. Hedef rengi bir RGB değerinden veya bir **görselden** (boya kutusu, renk kartelası, saçlı model fotoğrafı) alır.
5. Mevcut saç ile hedef rengi karşılaştırır ve **olası sonucu** açıklar: kaç seviye açmak gerekiyor, boya tek başına yeter mi, açıcı gerekir mi, önceden boyalı saçta ne olur, açılırken hangi alt ton çıkar.
6. **Yalnızca saçın rengini değiştiren** bir önizleme gösterir (yüz, kaş, göz, ten, giysi değişmez; saçın dokusu ve parlaklıkları korunur).
7. Sonuçları tek bir **analiz raporu** görselinde toplar: yüklenen fotoğraf ile program çıktısı yan yana, altında renk kareleri ve analizler (`ciktilar/` klasörüne PNG olarak kaydedilir).

## Hızlı başlangıç

**4 adımda test:**
1. Proje klasöründe bir kez: `pip install -r requirements.txt`
2. Fotoğrafı `fotograflar/` klasörüne **`foto.jpg`** adıyla koy (jpg, png veya webp). Başka bir ad kullanırsan 1. hücredeki `FOTOGRAF = "fotograflar/foto.jpg"` satırına o adı yaz.
3. `jupyter notebook` → `sac_rengi_olcer.ipynb` dosyasını aç.
4. **Kernel → Restart Kernel and Run All Cells.**

Ayrıntılar:

1. **Sadece çalıştırmak için:** Jupyter Notebook'ta `sac_rengi_olcer.ipynb` dosyasını aç ve **Run All** yap. Fotoğraf gerekmez: `fotograflar/foto.jpg` yoksa program bunu not olarak yazar ve örnek (sentetik) görüntüyü gösterir. Örnek görüntüde insan olmadığı için model saç bulamaz ve örneğe özel hazır kutuyu kullanır.
2. **Herhangi bir kişinin fotoğrafıyla denemek için:** Fotoğrafı (jpg, png veya webp; iPhone'un HEIC biçimi okunmaz) `fotograflar/` klasörüne `foto.jpg` adıyla koy ya da 1. hücredeki `FOTOGRAF = "fotograflar/foto.jpg"` satırına kendi dosya adını yaz. Run All yap. Saç otomatik bulunur; 3. hücredeki kanıt görselinde yeşil = ölçülen saç, turuncu = yüz, mavi = giysi ve altında "ölçüme giren yüz derisi / giysi / arka plan pikseli" sayıları yazar (0 olmalı).
3. **Hedef rengi seçmek için:** Türkçe renk adını yaz: `BOYA_RENGI = "yeşil"` (kullanılabilen adlar: siyah, koyu kahve, kahve, açık kahve, karamel, koyu sarı, sarı, açık sarı, küllü sarı, platin, gri, beyaz, bakır, kızıl, bordo, turuncu, mor, pembe, mavi, yeşil, lila, açık pembe, açık mavi, koyu mavi, açık yeşil, koyu yeşil; büyük/küçük harf ve Türkçe karakter fark etmez). İstersen RGB sayılarıyla da yazabilirsin: `BOYA_RENGI = (180, 120, 60)`. Tanınmayan ad ya da hatalı sayı girilirse uyarı verilip karamel kullanılır ya da bir görsel ver: `BOYA_GORSELI = "fotograflar/boya.jpg"` (örnek: `"ornek/ornek_boya.png"`). Saç daha önce boyandıysa `ONCEDEN_BOYALI = True` yap.

Dosya adı ve yolu Türkçe karakter içerebilir (ör. `"fotograflar/saç_kızıl.jpg"`). Tam yol yazacaksan ters bölü yerine `/` kullan: `"C:/Users/ad/Desktop/foto.jpg"`. `"C:\Users\..."` biçimi Python'da hata verir (ya da başına `r` koy: `r"C:\Users\..."`).

**Işık için önerilir:** Fotoğrafı, koyu veya renkli bir zeminin önünde tutulan **beyaz bir A4 kağıtla** çek. Program kağıdı **otomatik bulur** ve ışığı ona göre düzeltir. Kağıt bulunamazsa (ör. beyaz duvarın önünde) yerini `A4_KUTUSU = (sol, üst, sağ, alt)` biçiminde 0-1 oranlarıyla elle yazabilirsin.

En iyi sonuç için: saçı önden veya yandan, gün ışığında, flaşsız çek; tepeden gelen lambanın saçın üstüne doğrudan vurmasından kaçın (parlama saçı olduğundan açık gösterir).

Hatalı girdiyi denemek için: `FOTOGRAF = "ornek/bozuk_dosya.jpg"` yaz; program çökmeden uyarı verir ve örnek görüntüyle devam eder.

## Kurulum

Anaconda kuruluysa yalnızca OpenCV ve MediaPipe eksik olabilir:

```bash
pip install opencv-python mediapipe
jupyter notebook
```

Anaconda yoksa:

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

Notebook'u bu klasörün içinden aç: program `fotograflar/`, `ornek/` ve `modeller/` klasörlerini notebook'un yanında arar. İnternet bağlantısı gerekmez; bölütleme modeli `modeller/` klasöründedir.

`mediapipe` kurulu değilse program durmaz: kurulum komutunu gösteren bir uyarı verir ve saçı yalnızca elle verilen `SAC_KUTUSU` ile ölçer (örnek görüntü yine çalışır).

**Temiz kurulum testi:** Proje, GitHub'daki dosyalar boş bir klasöre kopyalanıp yeni bir Python sanal ortamında sıfırdan kuruldu ve çalıştırıldı: (1) `mediapipe` olmadan: uyarıyla, hatasız; (2) `pip install -r requirements.txt` sonrası: hatasız, sonuçlar geliştirme bilgisayarındakiyle birebir aynı (Python 3.14, OpenCV 5.1, MediaPipe 1.5).

## Klasör yapısı

| Yol | Açıklama |
|---|---|
| `sac_rengi_olcer.ipynb` | Ana notebook (yalnızca kod: 9 hücre) |
| `modeller/` | Saç bölütleme modeli (Google MediaPipe, Apache 2.0), kaynağı ve lisans metni |
| `ornek/` | Örnek girdiler: sentetik saç görüntüsü, örnek boya görseli, bunları üreten betik, bilerek bozuk bir dosya |
| `fotograflar/` | Test fotoğrafları (GitHub'a gönderilmez) |
| `docs/` | Hücre açıklamaları, satır açıklamaları, rapor ve sunum belgeleri, ekran görüntüleri |
| `ciktilar/` | Programın kaydettiği analiz raporları (PNG; GitHub'a gönderilmez) |
| `requirements.txt` | Gerekli paketler |

## Notebook hücreleri

| # | Hücre | Ne yapar |
|---|---|---|
| 1 | Ayarlar | Kütüphaneler ve tüm ayarlar (değiştirilecek tek yer) |
| 2 | Fotoğrafı yükle | Okuma, okunamazsa örnek görüntüye geçme, siyah-beyaz ve kutu kontrolleri |
| 3 | Saç maskesi | Bölütleme, gürültü temizleme, birden fazla kişide ana kişiyi seçme, saç bulunamazsa uyarı, kanıt görseli |
| 4 | Işık düzeltmesi | Beyaz referansa göre beyaz dengesi |
| 5 | Ölçüm | Lab medyan renk, 1-10 seviye, ton |
| 6 | Boya karşılaştırması | Hedef rengi (RGB veya görsel) ölçme, seviye farkı, ΔE, olası sonuç açıklaması |
| 7 | Renk önizlemesi | Yalnızca saçın rengini olası sonuca boyayan önizleme (görsel 8. hücredeki raporda); yüz ve giysi pikselinin değişmediği kontrolü |
| 8 | Analiz raporu | Yüklenen fotoğraf ile program çıktısı yan yana, altında renk kareleri ve tüm analizler; `ciktilar/` klasörüne PNG olarak kaydedilir |
| 9 | Sentetik test | Rengi bilinen yapay görüntülerle ışık düzeltmesinin doğruluk testi |

Her hücrenin ayrıntılı açıklaması: `docs/hucre_aciklamalari.md`.

## Yöntem

**1. Saç bölütleme (yalnızca saç).** Renk eşikleme siyah saçı siyah kaştan veya siyah kazaktan ayıramaz. Bu yüzden Google MediaPipe'ın hazır "Selfie Multiclass" bölütleme modeli kullanılır; model her pikseli şekil ve konuma göre 6 sınıftan birine ayırır (0 arka plan, 1 saç, 2 vücut derisi, 3 yüz derisi — kaş, göz, sakal dahil, 4 giysi, 5 aksesuar). Saç olasılığı %15'ten yüksek pikseller (ten, yüz ve giysi hariç) saç maskesini oluşturur; böylece ince uçlar da yakalanır. Ardından klasik görüntü işleme adımları uygulanır:
- **Morfolojik açma** ile küçük gürültüler silinir (3x3 çekirdek; ince uçlar silinmesin diye küçük tutulur).
- **Bağlantılı bileşen analizi** ile yüz parçaları sayılır; birden fazla kişi varsa yalnızca en büyük yüze değen saç parçaları tutulur.
- **Ölçüm maskesi** yalnızca modelin kesin "saç" dediği piksellerden oluşur; **aşındırma** ile saç kenarındaki, arka planla karışık renkli tel uçları ölçümden çıkarılır.
- Ölçülecek saç 500 pikselden azsa "saç bulunamadı" denir ve analiz durur.

**2. Işık düzeltmesi (beyaz dengesi).** Kullanıcı kağıdın yerini vermediyse program **beyaz kağıdı otomatik arar**: fotoğrafın en parlak bölgesine yakın, arka plan veya eşya sınıfındaki pikseller eşiklenir, morfolojik açmayla temizlenir, **kontur bulma** ile bölgeler çıkarılır; resmin kenarına değmeyen, fotoğrafın en az %1'i büyüklüğünde, **4 köşeli** (approxPolyDP) ve dikdörtgeni dolduran bölge kağıt kabul edilir (kenarlardaki gölgeden kaçınmak için içeriden alınır). Fotoğrafta beyaz bir referans varsa her renk kanalı, referans (255, 255, 255) olacak şekilde ölçeklenir. Bu, hem ışığın rengini hem loş ışığı düzeltir. Referans yoksa düzeltme yapılmaz (gray-world yöntemi denendi; saç kareyi kapladığında sonucu bozduğu için çıkarıldı).

**3. Renk ölçümü.** Saç pikselleri Lab renk uzayına çevrilir (0-1 ondalık girişle, L: 0-100). Lab'da iki renk arasındaki uzaklık gözün algısına RGB'den daha yakındır. Tipik saç rengi her kanalın **medyanı** ile bulunur; medyan, parlama ve gölge piksellerinden az etkilenir.

**4. Seviye ve ton.** Seviye açıklıktır: ölçülen rengin açıklığı (L), açıklığı en yakın referans renge göre seviyeye çevrilir. (Önce Lab'da renkle birlikte en yakın referans kullanılıyordu; tablo renkleri kahverengi tonlarında olduğu için renksiz gri saç 2 seviye koyu çıkıyordu.) (10 referans renk projede seçilmiş yaklaşık bir tablodur, bir boya markasının standardı değildir). Ton, rengin canlılığı (C = √(a² + b²)) ve renk açısı (h = atan2(b, a)) ile belirlenir: çok koyu → siyah; soluk ve açık → gri/beyaz; doğal saç açısı dışında canlı → fantezi; kırmızı payı yüksek → kızıl/bakır; aynı seviyedeki doğal saçtan belirgin soluk → küllü, belirgin canlı → altın.

**5. Hedef renk.** `BOYA_GORSELI` verilirse görsel aynı modelden geçirilir: görselde saçlı bir model varsa onun saçı, yoksa görselin ortasındaki renk (beyaz zemin, ten, yüz ve giysi hariç) ölçülür.

**6. Olası sonuç (kural tabanlı).** Kuaförlerin kullandığı genel kurallar uygulanır: kalıcı boya genellikle 1-2 seviye, yüksek açıcı boya yaklaşık 3 seviye açar; daha büyük farklarda önce açıcı (dekolorasyon) gerekir; boya eski boyayı açmaz; saç açılırken seviyeye göre kırmızı → turuncu → sarı alt ton ortaya çıkar; fantezi renkler koyu saçta görünmez. Sonuç "yaklaşık seviye + açıklama" olarak verilir.

**7. Renk önizlemesi.** Görüntü Lab'a çevrilir; saç piksellerinde açıklık ve renk, "hedef renk + pikselin kendi farkı" olarak yeniden hesaplanır, böylece saçın dokusu ve parlaklıkları korunur. Kenara yakın piksellerde bu fark azaltılır (`distanceTransform`), böylece saçın çevresinde parlak hâle oluşmaz. **Doğal görünüm:** aşırı parlak tellerin açıklığı yumuşatılır (`np.tanh`, hedeften en fazla 30 birim açık), gölgedeki tellerin rengi gerçek saçtaki gibi soluklaştırılır; böylece koyu saç açılırken metal gibi parlamaz. Maske hafifçe genişletilip Gauss bulanıklığıyla yumuşatılır; yüz, vücut derisi, giysi ve aksesuar piksellerinin ağırlığı sıfırlanır, yani bu pikseller kesinlikle değişmez. Hücre, önizlemede rengi değişen yüz ve giysi pikseli sayısını yazar (0).

## Test sonuçları

**Sentetik test (9. hücre, fotoğraf gerekmez).** Seviye tablosundaki 10 rengin her biriyle düz bir "saç" görüntüsü üretildi, köşesine beyaz kağıt kondu ve 4 farklı ışık uygulandı. Seviyesi tam doğru bulunan renk sayısı:

| Işık | Düzeltme kapalı | Düzeltme açık |
|---|---|---|
| Normal | 10/10 | 10/10 |
| Sarı | 8/10 | 10/10 |
| Mavi | 4/10 | 10/10 |
| Loş | 1/10 | 10/10 |

Bu test programın mantığını doğrular; gerçek fotoğraflardaki başarıyı göstermez.

**Gerçek fotoğraf testleri (saç kutusuna dokunulmadan, beyaz referans olmadan):**

| Fotoğraf | Saç bulundu | Ölçüme giren yüz / giysi / arka plan pikseli | Ölçülen | Gözle |
|---|---|---|---|---|
| Selfie: siyah saç, koyu kaş, sakal, siyah kulaklık | ✅ | 0 / 0 / 0 | Seviye 1, siyah | Siyah ✅ |
| Saç üstten (tavan lambası altında) | ✅ | 0 / 0 / 0 | Seviye 3, küllü | Siyah: lamba parlaması saçı açık gösteriyor ❌ |
| Portre: siyah saç, siyah sakal ve kaş, açık renk kazak | ✅ | 0 / 0 / 0 | Seviye 1, siyah | Siyah ✅ |
| Portre: açık kumral/sarı kısa saç, karanlık arka plan | ✅ | 0 / 0 / 0 | Seviye 5, doğal | Yaklaşık 6-7 (1-2 seviye koyu ölçüldü) 🟡 |
| Portre: kızıl, uzun düz saç | ✅ | 0 / 0 / 0 | Seviye 5, kızıl / bakır | Bakır kızıl, yaklaşık 6 (1 seviye koyu) 🟡 |
| Kuaför fotoğrafı: gri / küllü saç, saça dokunan el | ✅ | 0 / 0 / 0 | Seviye 7, gri / beyaz | Açık gri ✅ (el maskeye girmedi) |
| Portre: beyaz / gümüş kıvırcık saç | ✅ | 0 / 0 / 0 | Seviye 9, gri / beyaz | Beyaz ✅ |
| Kuaför fotoğrafı: çok açık sarı dalgalı saç | ✅ | 0 / 0 / 0 | Seviye 9, küllü / soğuk | Açık sarı (9-10) ✅ |
| Profil: siyah, belden uzun atkuyruğu | ✅ | 0 / 0 / 0 | Seviye 2, siyah | Siyah / çok koyu ✅ (uzun saçın büyük kısmı bulundu) |

Önizlemede rengi değişen yüz ve giysi pikseli tüm fotoğraflarda 0'dır.

**Işık ve beyaz referans (deneyler):** Beyaz referans olmadan programın verdiği ±1 seviye aralığı, 7 test fotoğrafının 7'sinde gözle tahmin edilen seviyeyi kapsadı (gözle tahmin yazarın değerlendirmesidir, ölçüm değildir). Orta tonların (kumral, kızıl) 1-2 seviye koyu ölçülme eğilimini gidermek için iki yöntem denendi ve **eklenmedi**:
- *Otomatik beyaz referans* (arka plandaki/giysideki açık ve renksiz pikseller): yalnızca renk dengesi hiçbir fotoğrafta seviyeyi değiştirmedi; renk + parlaklık düzeltmesi iki fotoğrafı gözden uzaklaştırdı (gri 7→8, siyah 2→3) ve açık mavi bir arka planı yanlışlıkla beyaz sandı.
- *Medyan yerine daha yüksek açıklık yüzdeliği* (%60-75): kumral saçı iyileştirdi (5→6) ama siyah saçı bozdu (2→3), kızıl saçı hiç değiştirmedi.

Sonuç: koyu ölçülme eğilimi ışığın renginden değil, teller arasındaki gölgelerden kaynaklanıyor görünmektedir; az sayıda fotoğrafa göre ayar yapmak aşırı uyum olacağından medyan korunmuştur. En güvenilir çözüm fotoğrafta beyaz kağıt kullanmaktır.

**Otomatik beyaz kağıt bulma (test):** Kağıt içermeyen 7 test fotoğrafının hiçbirinde yanlışlıkla kağıt bulunmadı (beyaz duvar, beyaz ceket ve açık mavi fon dahil). Fotoğraflara beyaz kağıt eklenip ışık bozulduğunda kağıt koyu/renkli zemin önündeyse bulundu ve seviye düzeldi: açık sarı saç loş ışıkta düzeltmesiz 5 → düzeltmeli 9 (normal ışıktaki değer 9); kumral saçta sarı, mavi ve loş ışıkta düzeltme sonrası seviye her ışıkta aynı çıktı. Kağıt beyaz duvar veya çok açık fon önündeyse arka planla birleştiği için bulunamadı; bu durumda düzeltme yapılmaz ve seviye ±1 aralıkla verilir (sonuç kötüleşmez). Kenar tabanlı (Canny) bir yöntem de denendi, bu durumu çözmediği için eklenmedi.

**Tepeden ışık parlaması uyarısı (test):** Tepe lambası saçın üstünü parlatıp siyah saçı açık ve gri gösteriyor (tepeden çekilmiş siyah saç seviye 3, L = 29, b = −7 ölçülmüştü). Program iki belirtiye bakar: (1) saç orta açıklıkta (20 ≤ L < 45) ama renksiz (canlılık < 8) — doğal siyah/kahve saç bu açıklıkta sıcak tondadır; (2) saçın üst üçte biri alt üçte birinden 8 birimden fazla açık (gri/beyaz saç hariç). Biri varsa "Saçta tepeden gelen ışık parlaması olabilir… lütfen fotoğrafı önden gelen yumuşak ışıkta, flaşsız tekrar çek" uyarısı verilir ve rapora eklenir. Test: 8 gerçek fotoğrafın hiçbirinde uyarı çıkmadı (alt sınır 15 iken doğal koyu saçlı bir fotoğrafta, L = 15.7, yanlış alarm çıkıyordu; sınır 20'ye çıkarıldı); fotoğraflara bilgisayarda tepe parlaması eklenip seviyenin değiştiği 3 durumun 3'ünde de uyarı çıktı (siyah saç 1 → 4, uzun siyah saç 2 → 3, kızıl saç). Gerçek tepe lambası fotoğrafları silindiği için yeniden test edilemedi; kurallar o fotoğrafların ölçülen değerlerine (L = 29, renksiz) uyar.

**Dip / uç farkı notu:** Saçın üst üçte biri ile alt üçte birinin (uçlar) seviyesi ayrıca ölçülür; 2 veya daha fazla seviye fark varsa "renk eşit dağılmamış (uzamış dip, ombre veya güneşte açılma olabilir)" notu yazılır. 8 gerçek fotoğraftan yalnızca uzun siyah saçta çıktı (üst 1, uçlar 3).

**Zor durumlar (bilgisayarda üretilmiş varyasyonlar, hiçbirinde program çökmedi):** iki kişi yan yana (yalnızca büyük yüzün saçı ölçüldü), küçük fotoğraf (300×400), siyah-beyaz fotoğraf (ton uyarısı), aşırı parlak fotoğraf (parlaklık uyarısı), saçın neredeyse görünmediği fotoğraf ("güvenilir olmayabilir" uyarısı), insan olmayan fotoğraf ("saç bulunamadı", sonraki hücreler atlandı), geçersiz kutu, bozuk/olmayan dosya.

**Olası sonuç açıklaması örnekleri:** siyah saç (1) → seviye 7 hedef: "boya tek başına kapatamaz, önce açıcı gerekir; yaklaşık 4. seviye, kızıl-turuncu alt ton". Seviye 7 → 9 ve saç önceden boyalı: "boya boyayı açmaz; saç yaklaşık 7. seviyede kalır". Siyah saç → pembe: "fantezi renkler koyu saçta görünmez, önce 8-10. seviyeye açmak gerekir".

## Sınırlar

- **Saç bölütleme hazır bir modele dayanır.** Siyah, açık kumral, kızıl, gri, beyaz, çok açık sarı ve belden uzun saçlı 10 gerçek fotoğrafın hepsinde saç bulundu ve ölçüme hiç yüz, giysi veya arka plan pikseli girmedi. Yine de test seti küçüktür (çoğu internetten alınmış, profesyonel ışıklı fotoğraflar); şapka, gözlük, kalabalık ve çok düşük ışıklı gerçek fotoğraflar test edilmedi. Yapay olarak açık renge boyanmış saçı model "aksesuar" sınıfına koydu; gerçek açık renk saçta bu görülmedi.
- **Işık:** Beyaz kağıt otomatik bulunur ama beyaz duvar veya çok açık fon önündeyse bulunamaz. Beyaz referans yoksa ölçüm, ortam ışığına ve telefonun otomatik ayarlarına göre yaklaşık ±1-2 seviye kayabilir; karanlık fotoğrafta sapma daha büyüktür (bilgisayarda karartılan fotoğrafta seviye 5 yerine 2 çıktı) (testlerde orta tonlar 1-2 seviye koyu ölçülme eğilimi gösterdi); program bu durumda seviyeyi aralıkla verir (ör. "5, muhtemelen 4-6"). Tepeden gelen güçlü lamba ışığı siyah saçı 2 seviye açık gösterdi; program bu durumda parlama uyarısı verip fotoğrafın yeniden çekilmesini önerir (parlamayı düzeltmez).
- **Seviye tablosu** bu proje için seçilmiş yaklaşık bir kabuldür; bir boya markasının standardı değildir. Gri/beyaz ve fantezi renklerde seviye yalnızca yaklaşık açıklığı gösterir.
- **Olası sonuç** genel kurallarla verilen bir tahmindir; boyanın markası, oksidan oranı, bekleme süresi, saçın yapısı ve önceki işlemler sonucu değiştirir. Fotoğraftan saçın daha önce boyanıp boyanmadığı anlaşılamaz; kullanıcı `ONCEDEN_BOYALI` ayarıyla belirtir.
- **Önizleme** gerçek bir boyama sonucu değildir; özellikle çok koyu saçı çok açık renge çevirirken saç dokusu yapay görünebilir.
- **Birden fazla kişi:** yalnızca en büyük yüzün saçı ölçülür; kişiler birbirine çok yakın ve saçları birbirine değiyorsa diğer kişinin saçı da karışabilir.
- **Dosya:** HEIC biçimi okunamaz. Ters bölülü (`\`) yol 1. hücrede Python hatası verir; `/` kullanılmalı.
- Model kartına göre bölütleme modeli gözetim veya kimlik tanıma amacıyla kullanılmamalıdır; bu proje yalnızca saç rengini ölçer.
