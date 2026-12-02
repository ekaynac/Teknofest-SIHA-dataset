# Kaynak tespiti: yöntem ve durum

Veri seti hazırlanırken kaynak bağlantıları kaydedilmemişti. Bu dosya, kaynakların sonradan nasıl tespit edildiğini anlatır. Tüm sonuçlar [`sources.csv`](sources.csv) dosyasındadır.

## Durum

| Durum | Video | Karelerin payı | Anlamı |
|---|---:|---:|---|
| `dogrulandi` | 33 | %82,2 | Kaynak video bulundu ve kareler görsel olarak eşleşti |
| `ekip_cekimi` | 1 | %1,5 | OTUS UCAV takımının kendi GoPro çekimi |
| `tahmini` | 5 | %11,1 | Kaynak kanal tahmin ediliyor, video bulunamadı |
| `bulunamadi` | 3 | %5,2 | Kaynak bilinmiyor |

## Yöntem

1. **Video listesi:** Kare dosya adları kaynak videonun adını taşır (`<Video>-frameN.jpg` veya `frameN-<Video>.jpg`). Toplam 42 video var. Kareler iki seferde çıkarıldı: 15 video 2022-12-06'da, 27 video 2023-01-11'de. Kaynak videoların bu tarihlerden önce yüklenmiş olması gerekir. Adlardaki `_Trim` eki, videonun Windows Fotoğraflar uygulamasıyla kırpıldığını gösterir; kaynakla ilgili bilgi taşımaz.
2. **Aday bulma:** Klasör adları YouTube başlıklarıyla eşleştirildi. Süleyman Demir ve Hakan ARAS kanallarının tüm video listeleri tarandı, ayrıca YouTube araması yapıldı.
3. **Görsel doğrulama:** Her videodan veri setine giren 10 kare, aday videodan 2–8 fps ile çıkarılan karelerle algısal özet (pHash, 64 bit) üzerinden karşılaştırıldı. Her veri seti karesi için aday videodaki en yakın kareye olan Hamming mesafesi hesaplandı.
   - Doğru eşleşmeler: medyan mesafe **0–9**, 10 karenin **8–10'u** ≤12.
   - Yanlış adaylar: medyan **16–21**, isabet 0–3/10.
   - Bu yüzden `dogrulandi` yalnızca görsel olarak doğrulanan eşleşmeler için kullanıldı. Başlık benzerliği tek başına yeterli sayılmadı.
4. **Tarih kontrolü:** Doğrulanan 33 videonun hepsi, karelerin çıkarıldığı tarihten önce yüklenmiş (en geç 2022-11-05).

## Kaynağı doğrulanamayan videolar

Aşağıdaki beş video Malatya'da çekilmiş. Başlık üslubu, uçaklar ve çekim yerleri Hakan ARAS (Malatya FPV Team) kanalıyla uyumlu. Kanalın mevcut videolarıyla görsel olarak karşılaştırıldı, eşleşme çıkmadı; videolar silinmiş veya gizlenmiş olabilir. Bu nedenle kaynak **tahmini** olarak işaretlendi.

| Veri setindeki ad | Kare | Tahmini kanal | Dayanak |
|---|---:|---|---|
| KorayinMiniTalonutakipettim | 907 | Hakan ARAS | Malatya çekimi; başlık üslubu ve uçaklar kanalla uyumlu |
| ZephyrileKorayinMiniTalonTakip | 559 | Hakan ARAS | Zephyr 2, Hakan ARAS'ın uçağı; Malatya çekimi |
| MalatyaFPVTeamOnatMaidenucusu | 491 | Hakan ARAS | "Malatya FPV Team" etiketi kanalın başlıklarında kullanılıyor |
| HavadaTakipCalismasi | 407 | Hakan ARAS | Kanalda benzer başlıklı video var, kareler eşleşmedi |
| ErhanZagiUcusu | 388 | Hakan ARAS | Kanalda Zagi videoları var, kareler eşleşmedi |

Kaynağı bilinmeyen videolar:

| Veri setindeki ad | Kare | Not |
|---|---:|---|
| WingchaseKVNYHISKR | 782 | Yabancı çekim |
| WingChase_Trim | 276 | Yabancı çekim |
| Chasingmyself | 226 | Türkiye çekimi |

Bu videoların kaynağını biliyorsanız lütfen bir issue açın veya PR gönderin.

## Kanallar (doğrulanan videolar)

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
