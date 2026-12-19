# Saç bölütleme modeli

`selfie_multiclass_256x256.tflite`, Google MediaPipe'ın hazır "Selfie Multiclass Segmentation" modelidir. Bu projede değiştirilmeden kullanılır.

- **Ne yapar:** Fotoğraftaki her pikseli 6 sınıftan birine ayırır: 0 arka plan, 1 saç, 2 vücut derisi, 3 yüz derisi (kaş, göz, sakal dahil), 4 giysi, 5 diğer (aksesuar: kulaklık, gözlük vb.). Proje yalnızca 1 numaralı "saç" sınıfını ölçer.
- **Kaynak:** https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite
- **Belgeler ve model kartı:** https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter ve https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Multiclass
- **Yazar:** Google (model kartı: Adel Ahmadyan, 10 Mayıs 2023)
- **Lisans:** Apache License 2.0. Lisans metni: `LICENSE-Apache-2.0.txt`
- **SHA-256:** `c6748b1253a99067ef71f7e26ca71096cd449baefa8f101900ea23016507e0e0`

Model kartına göre gözetim ve kimlik tanıma amaçlı kullanım kapsam dışıdır; bu proje yalnızca saç rengini ölçer.
