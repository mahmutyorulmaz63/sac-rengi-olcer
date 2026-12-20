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

1. **Anlamsal bölütleme (semantic segmentation):** Hazır derin öğrenme modeli her pikseli 6 sınıftan birine ayırır: arka plan, saç, vücut derisi, yüz derisi (kaş, göz, sakal dahil), giysi, aksesuar. Yalnızca "saç" sınıfı kullanılır.
2. **Morfolojik açma (opening):** Saç maskesindeki küçük gürültü noktalarını siler.
3. **Bağlantılı bileşen analizi (connected components):** Fotoğraftaki yüzleri sayar; birden fazla kişi varsa yalnızca en büyük yüze değen saç parçalarını tutar.
4. **Genişletme (dilation) ve aşındırma (erosion):** Yüz bölgesini saç çizgisine değecek kadar büyütür; saç maskesinin kenarlarını içeri çekerek arka planla karışık renkli tel uçlarını ölçümden çıkarır.
5. **Beyaz dengesi (white balance):** Fotoğraftaki beyaz bir referansa göre her renk kanalını ölçekleyerek ışığın renk etkisini düzeltir.
6. **CIE Lab renk uzayı:** İnsan algısına yakın renk uzayı; L açıklık, a yeşil-kırmızı, b mavi-sarı.
7. **Medyan:** Saçın tipik rengini parlama ve gölgeden az etkilenerek bulur.
8. **En yakın komşu eşleme:** Ölçülen rengi Lab'da en yakın referans seviyesine eşler.
9. **Canlılık (chroma) ve renk açısı (hue):** C = √(a² + b²), h = atan2(b, a); saçın tonunu (siyah, doğal, küllü, altın, kızıl/bakır, gri/beyaz, fantezi) belirler.
10. **ΔE (CIE76):** Lab'da iki renk arasındaki Öklid uzaklığı; mevcut saç ile hedef renk arasındaki farkın büyüklüğü.
11. **Kural tabanlı çıkarım:** Kuaförlerin genel kurallarıyla (boyanın açabileceği seviye, açıcı gereksinimi, boyalı saç, alt pigment) olası sonucu açıklar.
12. **Lab uzayında renk aktarımı ve alfa karışımı:** Saçın dokusunu koruyarak yalnızca saç piksellerinin rengini değiştirir; yüz ve giysi pikselleri değişmez.

## 4. Çalışma mantığı

[Ekran görüntüsü: akış şeması — isteğe bağlı]

1. **Ayarlar** (1. hücre): fotoğraf, hedef renk (RGB veya görsel), beyaz referans ve "önceden boyalı" bilgisi girilir.
2. **Yükleme** (2. hücre): fotoğraf okunur; okunamazsa uyarı verilip örnek görüntüye geçilir.
3. **Saç maskesi** (3. hücre): model pikselleri sınıflandırır, saç maskesi temizlenir, ana kişi seçilir, saç yoksa analiz durdurulur. Kanıt görseli ve "ölçüme giren yüz/giysi/arka plan pikseli" sayıları yazdırılır.
4. **Işık düzeltmesi** (4. hücre): beyaz referans varsa beyaz dengesi yapılır.
5. **Ölçüm** (5. hücre): saç piksellerinin Lab medyanı, seviyesi ve tonu bulunur.
6. **Karşılaştırma** (6. hücre): hedef rengin seviyesi ve tonu bulunur; seviye farkı, ΔE ve olası sonuç açıklaması yazdırılır.
7. **Önizleme** (7. hücre): saçın hedef renge ve olası sonuca boyanmış hali gösterilir.
8. **Analiz raporu** (8. hücre): yüklenen fotoğraf ile program çıktısı yan yana, altında renk kareleri ve tüm analizler; PNG olarak kaydedilir.
9. **Sentetik test** (9. hücre) ve **toplu test** (10. hücre, tablo ve görsel kartlar).

## 5. Geliştirme aşamaları

| Tarih | Aşama | Commit |
|---|---|---|
| 18 Aralık | Temel ölçüm: fotoğraf yükleme, elle seçilen saç kutusu, beyaz kağıtla ışık düzeltmesi, Lab medyan ölçümü, 1-10 seviye, boya karşılaştırması, sentetik test | Commit 1 |
| 19 Aralık | Hocanın "yalnızca saç" şartı: elle kutunun yetersiz olduğu ölçüldü (aynı selfie'de kutuya göre seviye 1-6 arası değişti); MediaPipe bölütleme modeline geçildi; kanıt görseli; birden fazla kişi, saç bulunamaması, siyah-beyaz ve aşırı parlak fotoğraf durumları | Commit 2 |
| 19-20 Aralık | Ton analizi, boya görseli, kural tabanlı olası sonuç açıklaması, yalnızca saçı boyayan önizleme, toplu test, belgeler | Commit 3 |

Geliştirme sırasında denenip **çıkarılan** yöntemler ve nedenleri:
- **Gray-world beyaz dengesi:** saç kareyi kapladığında sonucu bozdu (örnek görüntüde doğru seviye 7; gray-world 5, düzeltmesiz 6).
- **Simetrik parlama temizliği** (en parlak ve en koyu %5'i atmak): medyanı hiç değiştirmediği ölçüldü; işi medyan tek başına yapıyor.
- **Elle saç kutusu:** kaş, ten ve arka planı ayıramadığı için yerini otomatik saç maskesine bıraktı (yalnızca yedek olarak kaldı).
- **Kök-uç profili:** selfie ve internet fotoğraflarında saçın uçları görünmediği için anlamlı değildi.

## 6. Kod açıklaması

Notebook 10 hücreden oluşur; her hücrenin ayrıntılı açıklaması `docs/hucre_aciklamalari.md`, her satırın tek cümlelik açıklaması `docs/satir_aciklama.md` dosyasındadır. Kodda tekrar kullanılan fonksiyonlar:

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
2. **Gerçek fotoğraflar:** selfie (siyah saç, koyu kaş, sakal, siyah kulaklık); üstten saç fotoğrafı; siyah saç, siyah sakal ve kaşlı portre; açık kumral/sarı kısa saçlı portre.
3. **Zor durumlar:** iki kişi, küçük fotoğraf, siyah-beyaz fotoğraf, aşırı parlak fotoğraf, saçın neredeyse görünmediği fotoğraf, insan olmayan fotoğraf.
4. **Hatalı girdiler:** olmayan dosya, bozuk dosya, boş dosya, geçersiz kutu, okunamayan boya görseli.
5. **Hedef renk ve olası sonuç:** renk kartı görseli, saçlı model görseli, koyulaştırma, 2 seviye açma, 6 seviye açma, önceden boyalı saç, fantezi renk.

## 8. Test sonuçları

**Sentetik test** (seviyesi tam doğru bulunan renk sayısı):

| Işık | Düzeltme kapalı | Düzeltme açık |
|---|---|---|
| Normal | 10/10 | 10/10 |
| Sarı | 8/10 | 10/10 |
| Mavi | 3/10 | 10/10 |
| Loş | 1/10 | 10/10 |

**Gerçek fotoğraflar** (beyaz referans olmadan, saç kutusuna dokunulmadan):

| Fotoğraf | Ölçüme giren yüz / giysi / arka plan pikseli | Ölçülen | Gözle |
|---|---|---|---|
| Selfie: siyah saç, koyu kaş, sakal | 0 / 0 / 0 | Seviye 1, siyah | Siyah ✅ |
| Saç üstten, tavan lambası altında | 0 / 0 / 0 | Seviye 3, küllü | Siyah; lamba parlaması ❌ |
| Portre: siyah saç, siyah sakal ve kaş | 0 / 0 / 0 | Seviye 1, siyah | Siyah ✅ |
| Portre: açık kumral/sarı kısa saç | 0 / 0 / 0 | Seviye 5, doğal | Yaklaşık 6-7 🟡 |

Önizlemede rengi değişen yüz ve giysi pikseli tüm fotoğraflarda **0**'dır. Zor durumların ve hatalı girdilerin hiçbirinde program çökmedi; her biri için anlaşılır bir Türkçe uyarı verildi.

[Ekran görüntüleri: kanıt görseli (yeşil saç / turuncu yüz / mavi giysi), seviye ve ton çıktısı, olası sonuç açıklaması, önizleme, sentetik test tablosu, toplu test tablosu, uyarı örnekleri, `git log`]

## 9. Sonuç

Proje, bir kişinin fotoğrafından yalnızca saçı ayırarak saçın seviyesini ve tonunu ölçen, hedef renkle karşılaştırıp olası sonucu açıklayan ve yalnızca saçı boyayan bir önizleme üreten çalışır bir sistemdir. Hocanın temel şartı olan "kaş, göz, ten, sakal ve giysi analiz edilmemeli" koşulu, her pikseli sınıflandıran bir bölütleme modeli ve ardından uygulanan klasik görüntü işleme adımlarıyla sağlanmış; bu, her çalıştırmada "ölçüme giren yüz/giysi pikseli: 0" çıktısı ve renkli kanıt görseliyle gösterilmiştir.

## 10. Sınırlar ve gelecek çalışmalar

- Kızıl, gri/beyaz, çok açık sarı ve uzun saç gerçek fotoğrafla test edilmedi.
- Beyaz referans yoksa ölçüm yaklaşık ±1-2 seviye kayabilir; güçlü tepe ışığı saçı açık gösterir.
- Seviye tablosu yaklaşık bir kabuldür; bir boya markasının standardı değildir.
- Olası sonuç genel kurallara dayanan bir tahmindir; gerçek sonuç boyanın markasına, oksidan oranına ve saçın yapısına bağlıdır.
- Önizleme, çok koyu saçı çok açık renge çevirirken yapay görünebilir.
- Gelecekte: daha fazla saç rengi ve ışık koşuluyla etiketli test (±1 seviye doğruluk oranı), boya markalarının renk kartelalarıyla eşleme, fotoğraftan beyaz referansın otomatik bulunması.
