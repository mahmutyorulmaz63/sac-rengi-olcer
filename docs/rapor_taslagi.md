# Saç Rengi Ölçer — Proje Raporu (Taslak)

*Python ile Görüntü İşleme dersi final projesi*
*Öğrenci: [Ad Soyad], [Öğrenci No] — Teslim: 22 Aralık 2026*
*GitHub: https://github.com/mahmutyorulmaz63/sac-rengi-olcer*

> Bu taslak PDF rapora dönüştürülecektir. [Köşeli parantezli] yerler doldurulacak, "Ekran görüntüsü" yazan yerlere `docs/ekran_goruntuleri/` klasöründeki görseller eklenecektir.

---

## 1. Amaç

Saç boyası almadan önce insanlar "bu boya benim saçımda nasıl durur?" sorusunun cevabını tahminle verir: kutudaki renk, kişinin mevcut saç rengine göre çok farklı sonuç verebilir. Bu projenin amacı, kullanıcının yüklediği bir fotoğraftan **yalnızca saçı** ayırıp saçın rengini, seviyesini (1-10) ve tonunu ölçmek; kullanıcının hedeflediği boya rengiyle karşılaştırmak; olası boyama sonucunu açıklamak ve saçın yeni rengini önizlemektir.

Projenin temel teknik şartı (ders hocasının beklentisi): sistem fotoğraftaki kişinin **yalnızca saçını** analiz etmelidir. Kaşlar, kirpikler, gözler, ten, sakal, giysi ve arka plan sonuca karışmamalıdır; saç, kaş ve kazak aynı renkte (ör. hepsi siyah) olsa bile. Sistem yalnızca selfie'de değil, herhangi bir kişi fotoğrafında çalışmalıdır.

## 2. Kullanılan teknolojiler

| Teknoloji | Kullanım amacı |
|---|---|
| Python 3 | Programlama dili |
| Jupyter Notebook | Geliştirme ve çalıştırma ortamı |
| OpenCV (`opencv-python`) | Görüntü okuma, renk uzayı dönüşümleri (BGR, RGB, Lab), morfolojik işlemler, bağlantılı bileşen analizi, Gauss bulanıklığı |
| NumPy | Piksel dizileri üzerinde hesaplama (medyan, maskeler, vektör uzaklığı) |
| Matplotlib | Görüntülerin ve sonuçların ekranda gösterilmesi |
| MediaPipe (Google) | Hazır "Selfie Multiclass" görüntü bölütleme modeli (Apache 2.0 lisanslı) |
| Git / GitHub | Sürüm takibi |

## 3. Kullanılan algoritmalar ve yöntemler

1. **Anlamsal bölütleme (semantic segmentation):** Hazır derin öğrenme modeli her pikseli 6 sınıftan birine ayırır: arka plan, saç, vücut derisi, yüz derisi (kaş, göz, sakal dahil), giysi, aksesuar. Ölçümde yalnızca kesin "saç" pikselleri, önizlemede ise saç olasılığı %15'ten yüksek pikseller de kullanılır; böylece ince saç uçları da boyanır.
2. **Morfolojik açma (opening):** Saç maskesindeki küçük gürültü noktalarını siler.
3. **Bağlantılı bileşen analizi (connected components):** Fotoğraftaki yüzleri sayar; birden fazla kişi varsa yalnızca en büyük yüze değen saç parçalarını tutar.
4. **Genişletme (dilation) ve aşındırma (erosion):** Yüz bölgesini saç çizgisine değecek kadar büyütür; saç maskesinin kenarlarını içeri çekerek arka planla karışık renkli tel uçlarını ölçümden çıkarır.
5. **Otomatik beyaz kağıt bulma:** Eşikleme, morfolojik açma, kontur bulma (`findContours`) ve çokgen yaklaştırma (`approxPolyDP`) ile fotoğraftaki 4 köşeli beyaz kağıt bulunur.
6. **Beyaz dengesi (white balance):** Fotoğraftaki beyaz bir referansa göre her renk kanalını ölçekleyerek ışığın renk etkisini düzeltir.
7. **CIE Lab renk uzayı:** İnsan algısına yakın renk uzayı; L açıklık, a yeşil-kırmızı, b mavi-sarı.
8. **Medyan:** Saçın tipik rengini parlama ve gölgeden az etkilenerek bulur.
9. **En yakın komşu eşleme:** Ölçülen rengin açıklığını (L), açıklığı en yakın referans seviyesine eşler (seviye = açıklık).
10. **Canlılık (chroma) ve renk açısı (hue):** C = √(a² + b²), h = atan2(b, a); saçın tonunu (siyah, doğal, küllü, altın, kızıl/bakır, gri/beyaz, fantezi) belirler.
11. **ΔE (CIE76):** Lab'da iki renk arasındaki Öklid uzaklığı; mevcut saç ile hedef renk arasındaki farkın büyüklüğü.
12. **Kural tabanlı çıkarım:** Kuaförlerin genel kurallarıyla (boyanın açabileceği seviye, açıcı gereksinimi, boyalı saç, alt pigment) olası sonucu açıklar.
13. **Lab uzayında renk aktarımı ve alfa karışımı:** Saçın dokusunu koruyarak yalnızca saç piksellerinin rengini değiştirir; yüz ve giysi pikselleri değişmez. Aşırı parlak teller yumuşatılır ve gölgedeki teller daha soluk boyanır; böylece sonuç daha doğal görünür.
14. **Uzaklık dönüşümü (distance transform):** Her saç pikselinin kenara uzaklığını bulur; önizlemede kenardaki parlak hâleyi azaltmak için kullanılır.
15. **Bölgesel karşılaştırma:** Saçın üst ve alt üçte biri ayrı ölçülür; tepe ışığı parlaması ve dip/uç renk farkı buradan anlaşılır.

## 4. Çalışma mantığı

[Ekran görüntüsü: akış şeması — isteğe bağlı]

1. **Ayarlar** (1. hücre): fotoğraf (hazır ad: `foto.jpg`), hedef renk (26 Türkçe renk adından biri, RGB veya görsel), beyaz referans ve "önceden boyalı" bilgisi girilir.
2. **Yükleme** (2. hücre): fotoğraf okunur; okunamazsa uyarı verilip örnek görüntüye geçilir. Tanınmayan renk adında geçerli adlar listelenir ve karamel kullanılır.
3. **Saç maskesi** (3. hücre): model pikselleri sınıflandırır, saç maskesi temizlenir, ana kişi seçilir, saç yoksa analiz durdurulur. Kanıt görseli ve "ölçüme giren yüz/giysi/arka plan pikseli" sayıları yazdırılır.
4. **Işık düzeltmesi** (4. hücre): beyaz referans varsa beyaz dengesi yapılır.
5. **Ölçüm** (5. hücre): saç piksellerinin Lab medyanı, seviyesi ve tonu bulunur; parlama şüphesi ve dip/uç farkı varsa not yazılır.
6. **Karşılaştırma** (6. hücre): hedef rengin seviyesi ve tonu bulunur; seviye farkı, ΔE ve olası sonuç açıklaması yazdırılır.
7. **Önizleme** (7. hücre): saçın olası sonuca göre boyanmış hali hazırlanır (8. hücredeki raporda gösterilir).
8. **Analiz raporu** (8. hücre): yüklenen fotoğraf ile program çıktısı yan yana, altında renk kareleri ve tüm analizler; PNG olarak kaydedilir.
9. **Sentetik test** (9. hücre): ışık düzeltmesinin doğruluğunu ölçer.

## 5. Geliştirme aşamaları

| Tarih | Aşama | Commit |
|---|---|---|
| 18 Aralık | Temel ölçüm: fotoğraf yükleme, elle seçilen saç kutusu, beyaz kağıtla ışık düzeltmesi, Lab medyan ölçümü, 1-10 seviye, boya karşılaştırması, sentetik test | Commit 1 |
| 19 Aralık | Hocanın "yalnızca saç" şartı: elle kutunun yetersiz olduğu ölçüldü (aynı selfie'de kutuya göre seviye 1-6 arası değişti); MediaPipe bölütleme modeline geçildi; kanıt görseli; birden fazla kişi, saç bulunamaması, siyah-beyaz ve aşırı parlak fotoğraf durumları | Commit 2 |
| 19-20 Aralık | Ton analizi, boya görseli, kural tabanlı olası sonuç açıklaması, yalnızca saçı boyayan önizleme, toplu test, belgeler | Commit 3 (20 Aralık) |
| 21 Aralık | Türkçe renk adları, Türkçe karakterli dosya yolları, hazır dosya adı (`foto.jpg`), dip/uç farkı notu, parlama uyarısındaki yanlış alarmın giderilmesi, önizlemede kenar hâlesinin azaltılması, toplu test hücresinin çıkarılması ve kodun kısaltılması | Commit 4 |
| 22 Aralık | İnce saç uçlarının yakalanması, kanıt görselinde ölçülmeyen kenarın sarı gösterilmesi, tekrar eden kodların kaldırılması, önizlemenin daha doğal hâle getirilmesi, açık ve koyu fantezi renk adları, zor durum testleri, rapor ve sunum | Commit 5-9 |
| 23 Aralık | Davranışı değiştirmeyen son sadeleştirme (362 → 347 satır), eski ve yeni sürümün çıktılarının karşılaştırılması | Commit 10 |

Geliştirme sırasında denenip **çıkarılan** yöntemler ve nedenleri:
- **Gray-world beyaz dengesi:** saç kareyi kapladığında sonucu bozdu (örnek görüntüde doğru seviye 7; gray-world 5, düzeltmesiz 6).
- **Simetrik parlama temizliği** (en parlak ve en koyu %5'i atmak): medyanı hiç değiştirmediği ölçüldü; işi medyan tek başına yapıyor.
- **Elle saç kutusu:** kaş, ten ve arka planı ayıramadığı için yerini otomatik saç maskesine bıraktı (yalnızca yedek olarak kaldı).
- **Kök-uç profili (grafik):** uçların görünmediği fotoğraflarda anlamlı değildi; yerine yalnızca 2+ seviye fark varsa yazılan kısa dip/uç notu kondu.
- **Otomatik beyaz referans** (arka plandaki açık, renksiz pikseller): seviyeyi iyileştirmedi, iki fotoğrafı bozdu, açık mavi arka planı beyaz sandı.
- **Toplu test hücresi:** geliştirme sırasında kullanıldı; son kullanıcıya gerekmediği için çıkarıldı.
- **Tüm bulunan saçı ölçmek:** ince uçlar arka planla karıştığı için iki fotoğrafta seviyeyi 1 kaydırdı; bu yüzden uçlar yalnızca önizlemede kullanılıyor.
- **Kenar tabanlı (Canny) kağıt bulma:** beyaz duvar önündeki kağıdı da bulamadığı için parlaklık + kontur yöntemi tercih edildi.
- **Daha yüksek açıklık yüzdeliği** (%60-75): bir fotoğrafı iyileştirip diğerini bozdu; tutarlı değildi. Beyaz referans olmadan verilen ±1 aralık ise 7 test fotoğrafının 7'sinde gözle tahmin edilen seviyeyi kapsadı.

## 6. Kod açıklaması

Notebook 9 hücreden oluşur; her hücrenin ayrıntılı açıklaması `docs/hucre_aciklamalari.md`, her satırın tek cümlelik açıklaması `docs/satir_aciklama.md` dosyasındadır. Kodda tekrar kullanılan fonksiyonlar:

| Fonksiyon | Görevi |
|---|---|
| `kutu_gecerli_mi(kutu)` | Bir oran kutusunun geçerli olup olmadığını kontrol eder |
| `sac_maskesi_bul(resim)` | Saç maskesini bulur (bölütleme, temizleme, ana kişi seçimi) |
| `isik_duzelt(resim, a4_kutusu)` | Beyaz referansa göre beyaz dengesi yapar |
| `lab_cevir(pikseller)` | RGB pikselleri gerçek Lab değerlerine çevirir |
| `rengi_olc(pikseller)` | Medyan rengi ve en yakın seviyeyi bulur |
| `tonu_bul(lab, seviye)` | Saçın tonunu belirler |
| `boya_rengini_bul(yol)` | Hedef renk görselinden renk piksellerini çıkarır |
| `boyama_yorumu(...)` | Olası boyama sonucunu kurallarla açıklar |
| `saci_boya(...)` | Yalnızca saçın rengini değiştiren önizleme üretir |

## 7. Test senaryoları

1. **Sentetik test:** 10 bilinen renk × 4 ışık (normal, sarı, mavi, loş), ışık düzeltmesi kapalı ve açık.
2. **Gerçek fotoğraflar:** selfie (siyah saç, koyu kaş, sakal, siyah kulaklık); üstten saç fotoğrafı; siyah saç, siyah sakal ve kaşlı portre; açık kumral/sarı kısa saç; kızıl uzun saç; gri/küllü saç (saça dokunan el ile); beyaz kıvırcık saç; çok açık sarı dalgalı saç; belden uzun siyah atkuyruğu (profilden).
3. **Zor durumlar:** iki kişi, küçük fotoğraf, siyah-beyaz fotoğraf, aşırı parlak fotoğraf, saçın neredeyse görünmediği fotoğraf, insan olmayan fotoğraf; ayrıca bilgisayarda üretilen karanlık, bulanık, sarı ışıklı, yan dönmüş, çok küçük (154 piksel) ve 5 kat büyütülmüş fotoğraflar.
4. **Hatalı girdiler:** olmayan dosya, bozuk dosya, boş dosya, geçersiz kutu, okunamayan boya görseli.
5. **Hedef renk ve olası sonuç:** renk kartı görseli, saçlı model görseli, koyulaştırma, 2 seviye açma, 6 seviye açma, önceden boyalı saç, fantezi renk.
6. **Temiz kurulum:** GitHub'daki dosyalar boş bir klasöre kopyalanıp yeni bir sanal ortamda sıfırdan kuruldu; `mediapipe` olmadan (uyarıyla) ve `requirements.txt` ile tam kurulumla çalıştırıldı; ikisi de hatasız, sonuçlar geliştirme bilgisayarıyla aynı.

## 8. Test sonuçları

**Sentetik test** (seviyesi tam doğru bulunan renk sayısı):

| Işık | Düzeltme kapalı | Düzeltme açık |
|---|---|---|
| Normal | 10/10 | 10/10 |
| Sarı | 8/10 | 10/10 |
| Mavi | 4/10 | 10/10 |
| Loş | 1/10 | 10/10 |

**Gerçek fotoğraflar** (beyaz referans olmadan, saç kutusuna dokunulmadan):

| Fotoğraf | Ölçüme giren yüz / giysi / arka plan pikseli | Ölçülen | Gözle |
|---|---|---|---|
| Selfie: siyah saç, koyu kaş, sakal | 0 / 0 / 0 | Seviye 1, siyah | Siyah ✅ |
| Saç üstten, tavan lambası altında | 0 / 0 / 0 | Seviye 3, küllü | Siyah; lamba parlaması ❌ |
| Portre: siyah saç, siyah sakal ve kaş | 0 / 0 / 0 | Seviye 1, siyah | Siyah ✅ |
| Portre: açık kumral/sarı kısa saç | 0 / 0 / 0 | Seviye 5, doğal | Yaklaşık 6-7 🟡 |
| Portre: kızıl, uzun düz saç | 0 / 0 / 0 | Seviye 5, kızıl / bakır | Yaklaşık 6 🟡 |
| Gri / küllü saç, saça dokunan el | 0 / 0 / 0 | Seviye 7, gri / beyaz | Açık gri ✅ |
| Beyaz / gümüş kıvırcık saç | 0 / 0 / 0 | Seviye 9, gri / beyaz | Beyaz ✅ |
| Çok açık sarı dalgalı saç | 0 / 0 / 0 | Seviye 9, küllü / soğuk | Açık sarı ✅ |
| Profil: siyah, belden uzun atkuyruğu | 0 / 0 / 0 | Seviye 2, siyah | Siyah ✅ |

Önizlemede rengi değişen yüz ve giysi pikseli tüm fotoğraflarda **0**'dır. Zor durumların ve hatalı girdilerin hiçbirinde program çökmedi; her biri için anlaşılır bir Türkçe uyarı verildi.

**Zor durum testleri** (tek fotoğraftan bilgisayarda üretilen varyasyonlar; özgün seviye 5, sarı ışıkta 9):

| Durum | Ölçülen seviye | Değerlendirme |
|---|---|---|
| Çok küçük (154 piksel) | 5 | Aynı ✅ |
| 5 kat büyütülmüş | 5 | Aynı ✅ |
| Bulanık | 5 | Aynı ✅ |
| Yan dönmüş | 5 | Aynı ✅ |
| Sarı ışık (beyaz saç) | 8 | 1 seviye koyu, ton "doğal" çıktı; parlaklık ve parlama uyarısı verildi 🟡 |
| Karanlık (parlaklık %35) | 2 | 3 seviye koyu; beyaz referans gerekir ❌ |

**Saç uçları iyileştirmesi:** Uzun siyah saçta bulunan saç alanı yaklaşık %35, diğer 6 fotoğrafta %2-10 arttı; ölçülen seviyelerin hiçbiri değişmedi, önizlemede değişen yüz ve giysi pikseli 0 kaldı.

[Ekran görüntüleri: kanıt görseli (yeşil ölçülen saç / sarı ölçülmeyen kenar / turuncu yüz / mavi giysi), seviye ve ton çıktısı, olası sonuç açıklaması, önizleme, sentetik test tablosu, uyarı örnekleri, `git log`]

## 9. Sonuç

Proje, bir kişinin fotoğrafından yalnızca saçı ayırarak saçın seviyesini ve tonunu ölçen, hedef renkle karşılaştırıp olası sonucu açıklayan ve yalnızca saçı boyayan bir önizleme üreten çalışır bir sistemdir. Hocanın temel şartı olan "kaş, göz, ten, sakal ve giysi analiz edilmemeli" koşulu, her pikseli sınıflandıran bir bölütleme modeli ve ardından uygulanan klasik görüntü işleme adımlarıyla sağlanmış; bu, her çalıştırmada "ölçüme giren yüz/giysi pikseli: 0" çıktısı ve renkli kanıt görseliyle gösterilmiştir.

## 10. Sınırlar ve gelecek çalışmalar

- Test seti küçük (10 gerçek fotoğraf, çoğu profesyonel ışıklı internet fotoğrafı); şapka, gözlük, kalabalık ve gerçek düşük ışıklı fotoğraflar test edilmedi. Orta tonlar beyaz referans olmadan 1-2 seviye koyu ölçülme eğiliminde.
- Beyaz referans yoksa ölçüm yaklaşık ±1-2 seviye kayabilir. Karanlık fotoğrafta sapma daha büyüktür (testte 3 seviye) ve programın yazdığı ±1 aralık doğru değeri kapsamayabilir. Güçlü tepe ışığı saçı açık gösterir (program bunu algılayıp kullanıcıdan fotoğrafı yeniden çekmesini ister, düzeltmez).
- Seviye tablosu yaklaşık bir kabuldür; bir boya markasının standardı değildir.
- Olası sonuç genel kurallara dayanan bir tahmindir; gerçek sonuç boyanın markasına, oksidan oranına ve saçın yapısına bağlıdır.
- Önizleme, çok koyu saçı çok açık renge veya açık saçı siyaha çevirirken yapay görünebilir; tek tek uçuşan teller ve kısa saçta alın çizgisindeki ince bir şerit boyanmayabilir, saça yakın renkte arka planın küçük bir kısmı boyanabilir.
- Dip/uç karşılaştırması fotoğrafın dik olduğunu varsayar; yan dönmüş fotoğrafta anlamlı değildir.
- Gelecekte: daha fazla saç rengi ve ışık koşuluyla etiketli test (±1 seviye doğruluk oranı), boya markalarının renk kartelalarıyla eşleme, karanlık fotoğrafın algılanması, daha yüksek çözünürlüklü bir saç bölütleme modeli.
