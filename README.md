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
8. Klasördeki tüm fotoğrafları tek seferde test edip tablo ve görsel kartlar halinde raporlar.

## Hızlı başlangıç

1. **Sadece çalıştırmak için:** Jupyter Notebook'ta `sac_rengi_olcer.ipynb` dosyasını aç ve **Run All** yap. Fotoğraf gerekmez: varsayılan ayarlar örnek (sentetik) görüntüyü gösterir. Örnek görüntüde insan olmadığı için model saç bulamaz ve örneğe özel hazır kutuyu kullanır.
2. **Herhangi bir kişinin fotoğrafıyla denemek için:** Fotoğrafı (jpg, png veya webp; iPhone'un HEIC biçimi okunmaz) `fotograflar/` klasörüne koy ve 1. hücrede yalnızca `FOTOGRAF = "fotograflar/foto.jpg"` satırını değiştir. Run All yap. Saç otomatik bulunur; 3. hücredeki kanıt görselinde yeşil = ölçülen saç, turuncu = yüz, mavi = giysi ve altında "ölçüme giren yüz derisi / giysi / arka plan pikseli" sayıları yazar (0 olmalı).
3. **Hedef rengi seçmek için:** `BOYA_RENGI = (R, G, B)` yaz ya da bir görsel ver: `BOYA_GORSELI = "fotograflar/boya.jpg"` (örnek: `"ornek/ornek_boya.png"`). Saç daha önce boyandıysa `ONCEDEN_BOYALI = True` yap.

Fotoğrafı mutlaka `fotograflar/` klasörüne koy: OpenCV, Türkçe karakter içeren tam yolları (örneğin "Masaüstü") okuyamaz.

İsteğe bağlı ama önerilir: Fotoğrafta beyaz bir kağıt (veya beyaz bir duvar ya da tişört) varsa, onun yerini `A4_KUTUSU = (sol, üst, sağ, alt)` biçiminde 0-1 oranlarıyla yaz; ışık düzeltmesi buna göre yapılır.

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

## Klasör yapısı

| Yol | Açıklama |
|---|---|
| `sac_rengi_olcer.ipynb` | Ana notebook (yalnızca kod: 10 hücre) |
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
| 7 | Renk önizlemesi | Yalnızca saçın rengini değiştiren iki önizleme: hedef renk ve olası sonuç |
| 8 | Analiz raporu | Yüklenen fotoğraf ile program çıktısı yan yana, altında renk kareleri ve tüm analizler; `ciktilar/` klasörüne PNG olarak kaydedilir |
| 9 | Sentetik test | Rengi bilinen yapay görüntülerle ışık düzeltmesinin doğruluk testi |
| 10 | Toplu test | `fotograflar/` klasöründeki tüm fotoğrafları analiz eder; tablo ve her fotoğraf için saçı yeşil işaretli görsel kart |

Her hücrenin ayrıntılı açıklaması: `docs/hucre_aciklamalari.md`.

## Yöntem

**1. Saç bölütleme (yalnızca saç).** Renk eşikleme siyah saçı siyah kaştan veya siyah kazaktan ayıramaz. Bu yüzden Google MediaPipe'ın hazır "Selfie Multiclass" bölütleme modeli kullanılır; model her pikseli şekil ve konuma göre 6 sınıftan birine ayırır (0 arka plan, 1 saç, 2 vücut derisi, 3 yüz derisi — kaş, göz, sakal dahil, 4 giysi, 5 aksesuar). Yalnızca sınıf 1 alınır, ardından klasik görüntü işleme adımları uygulanır:
- **Morfolojik açma** ile küçük gürültüler silinir (çekirdek: fotoğrafın kısa kenarının %1'i).
- **Bağlantılı bileşen analizi** ile yüz parçaları sayılır; birden fazla kişi varsa yalnızca en büyük yüze değen saç parçaları tutulur.
- **Aşındırma** ile saç kenarındaki, arka planla karışık renkli tel uçları ölçümden çıkarılır.
- Ölçülecek saç 500 pikselden azsa "saç bulunamadı" denir ve analiz durur.

**2. Işık düzeltmesi (beyaz dengesi).** Fotoğrafta beyaz bir referans varsa her renk kanalı, referans (255, 255, 255) olacak şekilde ölçeklenir. Bu, hem ışığın rengini hem loş ışığı düzeltir. Referans yoksa düzeltme yapılmaz (gray-world yöntemi denendi; saç kareyi kapladığında sonucu bozduğu için çıkarıldı).

**3. Renk ölçümü.** Saç pikselleri Lab renk uzayına çevrilir (0-1 ondalık girişle, L: 0-100). Lab'da iki renk arasındaki uzaklık gözün algısına RGB'den daha yakındır. Tipik saç rengi her kanalın **medyanı** ile bulunur; medyan, parlama ve gölge piksellerinden az etkilenir.

**4. Seviye ve ton.** Seviye, ölçülen rengin Lab'da en yakın olduğu referans renge göre bulunur (10 referans renk projede seçilmiş yaklaşık bir tablodur, bir boya markasının standardı değildir). Ton, rengin canlılığı (C = √(a² + b²)) ve renk açısı (h = atan2(b, a)) ile belirlenir: çok koyu → siyah; soluk ve açık → gri/beyaz; doğal saç açısı dışında canlı → fantezi; kırmızı payı yüksek → kızıl/bakır; aynı seviyedeki doğal saçtan belirgin soluk → küllü, belirgin canlı → altın.

**5. Hedef renk.** `BOYA_GORSELI` verilirse görsel aynı modelden geçirilir: görselde saçlı bir model varsa onun saçı, yoksa görselin ortasındaki renk (beyaz zemin, ten, yüz ve giysi hariç) ölçülür.

**6. Olası sonuç (kural tabanlı).** Kuaförlerin kullandığı genel kurallar uygulanır: kalıcı boya genellikle 1-2 seviye, yüksek açıcı boya yaklaşık 3 seviye açar; daha büyük farklarda önce açıcı (dekolorasyon) gerekir; boya eski boyayı açmaz; saç açılırken seviyeye göre kırmızı → turuncu → sarı alt ton ortaya çıkar; fantezi renkler koyu saçta görünmez. Sonuç "yaklaşık seviye + açıklama" olarak verilir.

**7. Renk önizlemesi.** Görüntü Lab'a çevrilir; saç piksellerinde açıklık ve renk, "hedef renk + pikselin kendi farkı" olarak yeniden hesaplanır, böylece saçın dokusu ve parlaklıkları korunur. Saç kenarları Gauss bulanıklığıyla yumuşatılır; yüz, vücut derisi, giysi ve aksesuar piksellerinin ağırlığı sıfırlanır, yani bu pikseller kesinlikle değişmez. Hücre, önizlemede rengi değişen yüz ve giysi pikseli sayısını yazar (0).

## Test sonuçları

**Sentetik test (9. hücre, fotoğraf gerekmez).** Seviye tablosundaki 10 rengin her biriyle düz bir "saç" görüntüsü üretildi, köşesine beyaz kağıt kondu ve 4 farklı ışık uygulandı. Seviyesi tam doğru bulunan renk sayısı:

| Işık | Düzeltme kapalı | Düzeltme açık |
|---|---|---|
| Normal | 10/10 | 10/10 |
| Sarı | 8/10 | 10/10 |
| Mavi | 3/10 | 10/10 |
| Loş | 1/10 | 10/10 |

Bu test programın mantığını doğrular; gerçek fotoğraflardaki başarıyı göstermez.

**Gerçek fotoğraf testleri (saç kutusuna dokunulmadan, beyaz referans olmadan):**

| Fotoğraf | Saç bulundu | Ölçüme giren yüz / giysi / arka plan pikseli | Ölçülen | Gözle |
|---|---|---|---|---|
| Selfie: siyah saç, koyu kaş, sakal, siyah kulaklık | ✅ | 0 / 0 / 0 | Seviye 1, siyah | Siyah ✅ |
| Saç üstten (tavan lambası altında) | ✅ | 0 / 0 / 0 | Seviye 3, küllü | Siyah: lamba parlaması saçı açık gösteriyor ❌ |
| Portre: siyah saç, siyah sakal ve kaş, açık renk kazak | ✅ | 0 / 0 / 0 | Seviye 1, siyah | Siyah ✅ |
| Portre: açık kumral/sarı kısa saç, karanlık arka plan | ✅ | 0 / 0 / 0 | Seviye 5, doğal | Yaklaşık 6-7 (1-2 seviye koyu ölçüldü) 🟡 |

Önizlemede rengi değişen yüz ve giysi pikseli tüm fotoğraflarda 0'dır.

**Zor durumlar (bilgisayarda üretilmiş varyasyonlar, hiçbirinde program çökmedi):** iki kişi yan yana (yalnızca büyük yüzün saçı ölçüldü), küçük fotoğraf (300×400), siyah-beyaz fotoğraf (ton uyarısı), aşırı parlak fotoğraf (parlaklık uyarısı), saçın neredeyse görünmediği fotoğraf ("güvenilir olmayabilir" uyarısı), insan olmayan fotoğraf ("saç bulunamadı", sonraki hücreler atlandı), geçersiz kutu, bozuk/olmayan dosya.

**Olası sonuç açıklaması örnekleri:** siyah saç (1) → seviye 7 hedef: "boya tek başına kapatamaz, önce açıcı gerekir; yaklaşık 4. seviye, kızıl-turuncu alt ton". Seviye 7 → 9 ve saç önceden boyalı: "boya boyayı açmaz; saç yaklaşık 7. seviyede kalır". Siyah saç → pembe: "fantezi renkler koyu saçta görünmez, önce 8-10. seviyeye açmak gerekir".

## Sınırlar

- **Saç bölütleme hazır bir modele dayanır.** Siyah, kahverengi ve açık kumral saçlı gerçek fotoğraflarda doğru çalıştı. **Kızıl, gri/beyaz, çok açık sarı ve omuzlara inen uzun saç gerçek fotoğrafla test edilmedi.** Yapay olarak açık renge boyanmış saçı model "aksesuar" sınıfına koydu; gerçek açık renk saçta bu görülmedi ama dikkatli olunmalıdır.
- **Işık:** Beyaz referans yoksa ölçüm, ortam ışığına ve telefonun otomatik ayarlarına göre yaklaşık ±1-2 seviye kayabilir; program bu durumda seviyeyi aralıkla verir (ör. "5, muhtemelen 4-6"). Tepeden gelen güçlü lamba ışığı siyah saçı 2 seviye açık gösterdi.
- **Seviye tablosu** bu proje için seçilmiş yaklaşık bir kabuldür; bir boya markasının standardı değildir. Gri/beyaz ve fantezi renklerde seviye yalnızca yaklaşık açıklığı gösterir.
- **Olası sonuç** genel kurallarla verilen bir tahmindir; boyanın markası, oksidan oranı, bekleme süresi, saçın yapısı ve önceki işlemler sonucu değiştirir. Fotoğraftan saçın daha önce boyanıp boyanmadığı anlaşılamaz; kullanıcı `ONCEDEN_BOYALI` ayarıyla belirtir.
- **Önizleme** gerçek bir boyama sonucu değildir; özellikle çok koyu saçı çok açık renge çevirirken saç dokusu yapay görünebilir.
- **Birden fazla kişi:** yalnızca en büyük yüzün saçı ölçülür; kişiler birbirine çok yakın ve saçları birbirine değiyorsa diğer kişinin saçı da karışabilir.
- **Dosya:** HEIC biçimi ve Türkçe karakter içeren tam yollar okunamaz.
- Model kartına göre bölütleme modeli gözetim veya kimlik tanıma amacıyla kullanılmamalıdır; bu proje yalnızca saç rengini ölçer.
