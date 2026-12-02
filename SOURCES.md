# Kaynak tespiti: yöntem ve durum

Veri seti hazırlanırken kaynak bağlantıları kaydedilmemişti. Bu dosya, kaynakların sonradan nasıl tespit edildiğini anlatır. Tüm sonuçlar [`sources.csv`](sources.csv) dosyasındadır.

## Yöntem

1. **Video listesi:** Kare dosya adları kaynak videonun adını taşır (`<Video>-frameN.jpg` veya `frameN-<Video>.jpg`). Toplam 42 video var. Kareler iki seferde çıkarıldı: 15 video 2022-12-06'da, 27 video 2023-01-11'de. Kaynak videoların bu tarihlerden önce yüklenmiş olması gerekir.
2. **Aday bulma:** Klasör adları YouTube başlıklarıyla eşleştirildi (Süleyman Demir ve Hakan ARAS kanallarının tüm video listeleri ile YouTube araması).
3. **Görsel doğrulama:** Her videodan veri setine giren 10 kare, aday videodan 2–8 fps ile çıkarılan karelerle algısal özet (pHash, 64 bit) üzerinden karşılaştırıldı. Her veri seti karesi için aday videodaki en yakın kareye olan Hamming mesafesi hesaplandı.
   - Doğru eşleşmeler: medyan mesafe **0–9**, 10 karenin **8–10'u** ≤12.
   - Yanlış adaylar: medyan **16–21**, isabet 0–3/10.
   - Bu yüzden `confirmed` yalnızca görsel olarak doğrulanan eşleşmeler için kullanıldı. Başlık benzerliği tek başına yeterli sayılmadı.
4. **Tarih kontrolü:** Doğrulanan 33 videonun hepsi, karelerin çıkarıldığı tarihten önce yüklenmiş (en geç 2022-11-05).

## Durum

- 42 videodan **33'ü doğrulandı**. Bunlar karelerin **%82,2**'sini oluşturur.
- **9 videonun kaynağı bulunamadı** (karelerin %17,8'i). Bunların altısı Malatya'da çekilmiş görünüyor (Malatya FPV Team çevresi). Hakan ARAS kanalı, Malatya FPV Team üyelerinin kanalları ve Süleyman Demir'in 2019–2022 videoları görsel olarak tarandı, eşleşme çıkmadı. Silinmiş veya gizlenmiş olabilirler.

| Veri setindeki ad | Kare | Not |
|---|---:|---|
| KorayinMiniTalonutakipettim | 907 | Malatya, büyük olasılıkla Malatya FPV Team |
| WingchaseKVNYHISKR | 782 | Yabancı (Avrupa) çekim |
| ZephyrileKorayinMiniTalonTakip | 559 | Malatya, büyük olasılıkla Malatya FPV Team |
| MalatyaFPVTeamOnatMaidenucusu | 491 | Malatya FPV Team |
| HavadaTakipCalismasi | 407 | Malatya |
| ErhanZagiUcusu | 388 | Malatya |
| GH010012_Trim | 381 | GoPro ham dosya adı; Süleyman Demir videolarıyla aynı seferde çıkarıldı |
| WingChase_Trim | 276 | Yabancı çekim |
| Chasingmyself | 226 | Karlı dağ ve kampüs manzarası |

Bu videoların kaynağını biliyorsanız lütfen bir issue açın veya PR gönderin.

## Kanallar

| Kanal | Video | Kare payı |
|---|---:|---:|
| [süleyman demir](https://www.youtube.com/channel/UC6niKT4b2D9rVnyHpC1O2BQ) | 14 | %30,7 |
| [Hakan ARAS](https://www.youtube.com/channel/UC7pS6oZJSK5NDul0Tuc3ROA) | 10 | %29,6 |
| NURK FPV | 2 | %7,5 |
| Ed Ricker | 2 | %4,1 |
| DIGITAL RC | 1 | %4,0 |
| Blackstar FPV | 1 | %2,3 |
| LittleWing FPV | 1 | %1,9 |
| Stunt Double FPV | 1 | %1,4 |
| Elliot Drives | 1 | %0,7 |

Video bazında bağlantılar, yükleme tarihleri ve eşleşme skorları için: [`sources.csv`](sources.csv).
