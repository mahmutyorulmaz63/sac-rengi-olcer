# Sunum Notları — Saç Rengi Ölçer

## Slayt iskeleti (7 slayt, ~7-8 dakika)

**1. Başlık ve problem (30 sn)**
- "Saç Rengi Ölçer: Fotoğraftan yalnızca saçı ayırıp rengini ölçen ve boyama sonucunu açıklayan sistem."
- Problem: Boya kutusundaki renk, mevcut saç rengine göre çok farklı sonuç verir; insanlar bunu tahminle karar veriyor.

**2. Hocanın şartı ve zorluk (1 dk)**
- Sistem yalnızca saçı analiz etmeli; kaş, kirpik, göz, ten, sakal, giysi, arka plan karışmamalı.
- Zorluk: siyah saç, siyah kaş ve siyah kazak **aynı renk** → renge bakarak ayrılamaz.
- Kanıt: ilk sürümde elle kutuyla aynı selfie'de kutunun yerine göre seviye 1 ile 6 arası çıktı.

**3. Çözüm: saç maskesi (1,5 dk)**
- Hazır bölütleme modeli her pikseli 6 sınıfa ayırır: arka plan, saç, vücut derisi, yüz derisi (kaş, göz, sakal dahil), giysi, aksesuar.
- Üstüne klasik görüntü işleme: morfolojik açma, bağlantılı bileşenler (ana kişi), aşındırma (tel uçları).
- İki maske: **ölçüm** için yalnızca kesin saç (yeşil), **önizleme** için ince uçlar da dahil (sarı kısım).
- **Demo:** siyah saç + siyah sakal + siyah kaş portresi → kanıt görseli + "ölçüme giren yüz pikseli: 0".

**4. Ölçüm: seviye ve ton (1 dk)**
- Beyaz kağıt otomatik bulunur (eşikleme + kontur + 4 köşe) ve ışık ona göre düzeltilir (beyaz dengesi).
- Lab renk uzayı + medyan → seviye (1-10) ve ton (siyah, doğal, küllü, altın, kızıl, gri, fantezi).

**5. Hedef renk, olası sonuç, önizleme (1,5 dk)**
- Hedef renk: Türkçe ad (ör. "yeşil"), RGB ya da görsel (kutudaki modelin saçı otomatik bulunur).
- Kurallar: boya 1-2 seviye açar, 3-4 seviye için yüksek açıcı, 5+ için dekolorasyon; boya boyayı açmaz; alt ton.
- **Demo:** önizleme — yalnızca saçın rengi değişiyor, "rengi değişen yüz pikseli: 0".

**6. Testler (1 dk)**
- Sentetik test: loş ışıkta düzeltme kapalı 1/10 → açık 10/10.
- Gerçek fotoğraflar (10): siyah, kızıl, gri, beyaz, açık sarı ve belden uzun saçın hepsinde saç bulundu, yüz pikseli 0; siyah 1-2, gri 7, beyaz ve açık sarı 9; orta tonlar 1-2 seviye koyu (kumral 5, kızıl 5); tepe lambası altında siyah saç 3 (parlama).
- Zor durumlar: iki kişi, siyah-beyaz, aşırı parlak, saç yok, bozuk dosya, bulanık, yan dönmüş, çok küçük → hiçbirinde çökme yok.
- Dürüst sonuç: karanlık fotoğrafta aynı saç 5 yerine 2 ölçüldü → beyaz kağıt bu yüzden önemli.

**7. Sınırlar ve sonuç (30 sn)**
- Test seti küçük (10 gerçek fotoğraf); beyaz referans yoksa ±1-2 seviye, karanlıkta daha fazla; olası sonuç bir tahmin.
- Sonuç: hocanın şartı sağlandı ve her çalıştırmada sayıyla kanıtlanıyor.

## Canlı demo sırası

1. Notebook'u aç → **Kernel → Restart Kernel and Run All Cells** (fotoğrafsız da çalıştığını göster).
2. Fotoğrafı `fotograflar/foto.jpg` adıyla koy, istersen `BOYA_RENGI = "yeşil"` yaz → Run All → 3. hücredeki kanıt görseli, 5-7. hücreler.
3. `BOYA_GORSELI = "ornek/ornek_boya.png"` → 6-7. hücreler (görselden renk).
4. `ONCEDEN_BOYALI = True` ve açık bir hedef → "boya boyayı açmaz" açıklaması.
5. 8. hücre: analiz raporu (yan yana fotoğraf + altta analizler), `ciktilar/` klasöründeki PNG.

## Hoca sorabilir — kısa cevaplar

**Neden saçı renge bakarak ayırmadınız?**
Siyah saç, siyah kaş ve siyah kazak aynı renktedir; eşikleme veya renk kümeleme bunları ayıramaz. Model şekil ve konuma bakarak ayırıyor.

**Derin öğrenme kullandınız mı? Modeli siz mi eğittiniz?**
Hayır, eğitmedik. Google MediaPipe'ın hazır, Apache 2.0 lisanslı bölütleme modelini kullandık. Modelin verdiği sınıf haritası üzerine maske temizleme, ana kişi seçimi, ölçüm, ton, kurallar ve önizlemeyi biz yazdık.

**Kaşın saç sayılmadığını nasıl kanıtlıyorsunuz?**
3. hücre, ölçüme giren piksellerden kaçının "yüz derisi" sınıfında olduğunu sayıyor: 0. Ayrıca kanıt görselinde ölçülen saç yeşil; sarı kısım saçın ölçüme katılmayan kenarı. Selfie'de kaş, göz ve sakal bölgelerinin %100'ü "yüz derisi" sınıfına girdi.

**Kanıt görselindeki sarı kısım ne?**
Modelin saç bulduğu ama arka planla karışmış olabilecek kenar ve ince uçlar. Seviyeyi bozmasın diye ölçmüyoruz, yalnızca önizlemede boyuyoruz. Ölçüme katmayı denedik, iki fotoğrafta seviye 1 kaydı.

**Saç uçları neden bazen kaçıyor?**
Model fotoğrafa 256x256 boyutunda bakıyor, tek tek teller bu boyutta kayboluyor. Saç olasılığı eşiğini %15'e indirerek uçların çoğunu yakaladık; uçuşan teller hâlâ kaçabiliyor.

**Neden Lab, neden RGB değil?**
RGB'de iki rengin sayısal farkı gözün gördüğü farka benzemez. Lab'da L açıklık, a ve b renk eksenidir; iki renk arasındaki uzaklık (ΔE) algıya daha yakındır. Seviye esasen açıklıktır, L bunu doğrudan verir.

**Neden ortalama değil medyan?**
Saçta parlama (beyazımsı) ve gölge (çok koyu) pikselleri vardır; ortalama bunlardan etkilenir, medyan (ortadaki değer) çok az etkilenir.

**Neden Lab'a çevirirken 255'e bölüyorsunuz?**
OpenCV'ye 0-255 tam sayı verilirse L'yi de 0-255'e sıkıştırır; 0-1 ondalık verilirse gerçek Lab verir (L: 0-100).

**Işık düzeltmesi nasıl çalışıyor? Ne zaman hatalı olur?**
Beyaz kağıdın gerçekte beyaz olduğunu biliyoruz; fotoğraftaki ortalama rengini bulup her kanalı kağıt 255 olacak şekilde çarpıyoruz. Kağıt "patlamışsa" (255'e doymuşsa) veya kağıt kutusu yanlışsa düzeltme bozulur. Kağıt yoksa düzeltme yapılmaz; sonuç ±1-2 seviye, karanlıkta daha fazla kayabilir.

**Beyaz referans yoksa ne yapıyorsunuz? Otomatik bulamaz mısınız?**
Fotoğrafta beyaz bir A4 kağıt varsa program onu otomatik buluyor: eşikleme + kontur bulma + 4 köşe kontrolü (klasik görüntü işleme). Kağıt olmayan 7 fotoğrafta hiç yanlış kağıt bulmadı; kağıtlı ve loş ışıklı fotoğrafta seviyeyi 5'ten 9'a (doğru değere) düzeltti. Kağıt yoksa seviyeyi ±1 aralıkla veriyoruz; 7 test fotoğrafının 7'sinde gözle tahmin edilen seviye bu aralıkta. Otomatik beyaz referansı (arka plandaki açık, renksiz pikseller) denedik: hiçbir fotoğrafı iyileştirmedi, ikisini bozdu, açık mavi arka planı beyaz sandı; bu yüzden eklemedik.

**Tepeden gelen ışık ne olacak?**
Parlamayı düzeltemiyoruz ama algılıyoruz: saç orta açıklıkta ama renksizse ya da üstü altından belirgin açıksa "tepeden ışık parlaması olabilir, fotoğrafı önden gelen yumuşak ışıkta tekrar çek" uyarısı veriyoruz. Gerçek 8 fotoğrafta yanlış alarm yok; yapay parlamalı 3 fotoğrafın 3'ünde uyarı çıktı.

**Bilgisayarımda mediapipe yoksa ne olur?**
Program durmaz: "pip install mediapipe" komutunu gösteren bir uyarı verir ve saçı elle verilen kutuyla ölçer. Projeyi temiz bir ortamda sıfırdan kurup hem mediapipe'siz hem tam kurulumla test ettik; ikisi de hatasız.

**Gray-world'ü neden kullanmadınız?**
Denedik: saç kareyi kapladığında "ortalama gri olmalı" varsayımı yanlış; örnek görüntüde doğru seviye 7 iken gray-world 5, düzeltmesiz 6 buldu. Sonucu bozduğu için çıkardık.

**Birden fazla kişi varsa ne oluyor?**
Yüz parçalarını sayıyoruz (bağlantılı bileşenler); en büyük yüz ana kişi. Saç maskesini parçalara bölüp yalnızca ana yüze değen saç parçalarını tutuyoruz. Uyarı veriyoruz.

**Saç hiç görünmüyorsa?**
Ölçülecek saç 500 pikselden azsa "saç bulunamadı, analiz yapılamadı" diyor; sonraki hücreler hata vermeden atlanıyor.

**Olası sonucu nasıl tahmin ediyorsunuz? Bu doğru mu?**
Kuaförlerin genel kurallarıyla: kalıcı boya 1-2 seviye açar, 3-4 seviye için yüksek açıcı, daha fazlası için dekolorasyon gerekir; boya eski boyayı açmaz; açılan saçta seviyeye göre kırmızı-turuncu-sarı alt ton çıkar. Bu bir tahmindir; programda da her seferinde "bu bir tahmindir" yazıyor.

**Önizlemede yüzün değişmediğini nasıl biliyorsunuz?**
Ağırlık maskesinde yüz, vücut derisi, giysi ve aksesuar piksellerini sıfırlıyoruz; sonra önizlemede rengi değişen yüz ve giysi pikselini sayıyoruz: 0.

**Önizlemede saçın dokusu nasıl korunuyor?**
Her pikselin yeni rengi = hedef renk + o pikselin saçın tipik renginden farkı. Yani açık ve koyu teller korunuyor, genel renk değişiyor. Doğal dursun diye aşırı parlak telleri yumuşatıyor, gölgedeki telleri daha soluk boyuyoruz.

**Seviye tablosu nereden?**
Projede seçilmiş, siyahtan açık sarıya 10 yaklaşık referans renk. Bir boya markasının resmi standardı değil; raporda ve README'de bunu açıkça yazdık.

**Hangi durumda program yanlış sonuç verir?**
Güçlü tepe ışığı (siyah saçı 2 seviye açık gösterdi), beyaz referans olmaması, filtreli veya düzenlenmiş fotoğraflar, karanlık fotoğraf (testte seviye 5 yerine 2), şapka/gözlük/kalabalık (test edilmedi), çok koyu saçı çok açık renge çeviren önizleme.

**Neden notebook'ta açıklama yok?**
Notebook'ta yalnızca kod var; açıklamalar `docs/hucre_aciklamalari.md` dosyasında, her satırın açıklaması `docs/satir_aciklama.md` dosyasında.
