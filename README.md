# Saç Rengi Ölçer

Telefonla çekilmiş bir selfie'den veya saç fotoğrafından **yalnızca saçı** ayırıp saçın rengini ve seviyesini (1-10) ölçen, seçilen boya rengiyle karşılaştırıp farkı sayıyla gösteren bir Python / Jupyter Notebook projesi.

> Bu proje bir **ölçüm** aracıdır. Boyanın saçta gerçekte nasıl görüneceğini tahmin etmez, garanti etmez.

*Görüntü İşleme dersi final projesi. (Taslak: bölümler geliştirme ilerledikçe doldurulacak.)*

## Hızlı başlangıç

1. **Sadece çalıştırmak için:** Jupyter Notebook'ta `sac_rengi_olcer.ipynb` dosyasını aç ve **Run All** yap. Fotoğraf gerekmez: ayarlar varsayılan olarak örnek (sentetik) görüntüyü gösterir. Örnek görüntüde insan olmadığı için model saç bulamaz ve yedek kutuyu kullanır; program saç seviyesini, boya karşılaştırmasını ve en sonda sentetik test tablosunu yazar.
2. **Herhangi bir kişinin fotoğrafıyla (selfie, portre, saç fotoğrafı) denemek için:** Fotoğrafı (jpg, png veya webp; iPhone'un HEIC biçimi okunmaz) `fotograflar/` klasörüne koy ve 1. hücrede yalnızca `FOTOGRAF = "fotograflar/selfie.jpg"` satırını değiştir. Sonra Run All yap. **Saç otomatik bulunur:** kaşlar, gözler, ten, sakal, giysi ve arka plan ölçüme girmez. 3. hücredeki kanıt görselinde yeşil = ölçülen saç, turuncu = yüz, mavi = giysi; altında "ölçüme giren yüz derisi / giysi / arka plan pikseli" sayıları yazar (0 olmalı).

   Fotoğrafı mutlaka bu klasöre koy: OpenCV, Türkçe karakter içeren tam yolları (örneğin "Masaüstü") okuyamaz.
3. **Özel durumlar program tarafından yakalanır:** birden fazla kişi varsa yalnızca en büyük yüzün saçı ölçülür; saç hiç görünmüyorsa (şapka, kel, insan yok) "saç bulunamadı" denir ve analiz durur (istersen 1. hücrede `SAC_KUTUSU = (sol, üst, sağ, alt)` ile bölgeyi elle verebilirsin); saç çok az görünüyorsa, fotoğraf siyah-beyazsa veya saç aşırı parlaksa uyarı verilir.

İsteğe bağlı ama önerilir: Fotoğrafta beyaz bir kağıt (veya beyaz bir duvar ya da tişört) varsa, onun yerini aynı biçimde `A4_KUTUSU` satırına yaz; ışık düzeltmesi buna göre yapılır.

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

Notebook'u bu klasörün içinden aç: program `fotograflar/` ve `ornek/` klasörlerini notebook'un yanında arar.

## Klasör yapısı

| Yol | Açıklama |
|---|---|
| `sac_rengi_olcer.ipynb` | Ana notebook (sadece kod: 7 hücre, 148 satır) |
| `modeller/` | Saç bölütleme modeli (Google MediaPipe, Apache 2.0), kaynağı ve lisans metni |
| `fotograflar/` | Kendi fotoğrafların (GitHub'a gönderilmez) |
| `ornek/` | Örnek girdiler: sentetik saç görüntüsü, onu üreten betik, bilerek bozuk bir dosya |
| `docs/hucre_aciklamalari.md` | Her hücrenin ne yaptığının açıklaması |
| `docs/ekran_goruntuleri/` | Rapor için ekran görüntüleri |
| `requirements.txt` | Gerekli paketler |

## Yöntem

*(Eklenecek: ışık düzeltmesi, saç bölgesi, Lab renk ölçümü, seviye hesabı, boya karşılaştırması.)*

## Test sonuçları

*(Eklenecek.)*

## Sınırlar

*(Eklenecek: kamera otomatik beyaz dengesi, seviye ölçeğinin yaklaşık olması, gerçek boya sonucunun garanti edilmemesi.)*
