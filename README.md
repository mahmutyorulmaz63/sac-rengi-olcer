# Saç Rengi Ölçer

Telefonla çekilmiş bir saç fotoğrafından saçın rengini ve seviyesini (1-10) ölçen, seçilen boya rengiyle karşılaştırıp farkı sayıyla gösteren bir Python / Jupyter Notebook projesi.

> Bu proje bir **ölçüm** aracıdır. Boyanın saçta gerçekte nasıl görüneceğini tahmin etmez, garanti etmez.

*Görüntü İşleme dersi final projesi. (Taslak: bölümler geliştirme ilerledikçe doldurulacak.)*

## Hızlı başlangıç (3 adım)

1. **Sadece çalıştırmak için:** Jupyter Notebook'ta `sac_rengi_olcer.ipynb` dosyasını aç ve **Run All** yap. Fotoğraf gerekmez: ayarlar varsayılan olarak örnek görüntüyü gösterir; program saç seviyesini, boya karşılaştırmasını ve en sonda sentetik test tablosunu yazar.
2. **Kendi saç fotoğrafınla denemek için:** Saçın **yakından** çekilmiş bir fotoğrafını (jpg, png veya webp; iPhone'un HEIC biçimi okunmaz) `fotograflar/` klasörüne koy. 1. hücrede şu üç satırı değiştir:
   - `FOTOGRAF = "fotograflar/sac2.jpg"` (fotoğrafın adı)
   - `SAC_KUTUSU = (sol, üst, sağ, alt)`: saçın yeri (aşağıya bak)
   - `A4_KUTUSU = None`: fotoğrafta beyaz kağıt yoksa. **Bunu unutma:** varsayılan değer örnek görüntüdeki kağıdın yeridir; değiştirmezsen program senin fotoğrafında yanlış bölgeyi beyaz sanabilir.

   Fotoğrafı mutlaka bu klasöre koy: OpenCV, Türkçe karakter içeren tam yolları (örneğin "Masaüstü") okuyamaz.
3. **Saç kutusunu ayarla:** Run All yap. 2. hücredeki görüntünün eksenlerinde 0.0-1.0 oranları vardır. Saçın kapladığı alanı buradan okuyup `SAC_KUTUSU` satırına yaz ve tekrar çalıştır. Kırmızı kutunun içinde **sadece saç** olmalı (yüz, cilt veya arka plan girmemeli).

İsteğe bağlı ama önerilir: Fotoğrafta beyaz bir kağıt (veya beyaz bir duvar ya da tişört) varsa, onun yerini aynı biçimde `A4_KUTUSU` satırına yaz; ışık düzeltmesi buna göre yapılır.

En iyi sonuç için: saçı önden veya yandan, gün ışığında, flaşsız çek; tepeden gelen lambanın saçın üstüne doğrudan vurmasından kaçın (parlama saçı olduğundan açık gösterir).

Hatalı girdiyi denemek için: `FOTOGRAF = "ornek/bozuk_dosya.jpg"` yaz; program çökmeden uyarı verir ve örnek görüntüyle devam eder.

## Kurulum

Anaconda kuruluysa yalnızca OpenCV eksik olabilir:

```bash
pip install opencv-python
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
| `sac_rengi_olcer.ipynb` | Ana notebook (sadece kod: 6 hücre, 75 satır) |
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
