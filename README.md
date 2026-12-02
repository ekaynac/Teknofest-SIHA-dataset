### Teknofest 2022 Savaşan İHA Yarışması için OTUS UCAV takımımızca modelimize eğitilen verisetinin ham halidir.


# Veriseti Hakkında Bilgiler
* Olduğu haliyle Ultralytics YOLOv5 (v6.2 branch'iyle denenmiştir) ile uyumlu formattadır.
* **21.978 eğitim, 2.834 doğrulama** karesi var (toplam 24.812). Bu kareler 42 videodan çıkarılmıştır: 41'i YouTube'da herkese açık yayımlanmış videolar, 1'i OTUS UCAV takımının kendi çekimi. Ayrıntılı dağılım için: [ANALYTICS.md](ANALYTICS.md).
* YouTube videoları ağırlıklı olarak iki kanaldan alınmıştır: [Süleyman Demir](https://www.youtube.com/channel/UC6niKT4b2D9rVnyHpC1O2BQ) (14 video, karelerin %30,7'si) ve [Hakan ARAS](https://www.youtube.com/channel/UC7pS6oZJSK5NDul0Tuc3ROA) (10 doğrulanmış video, %29,6). Geri kalanlar farklı FPV kanallarındandır. Her videonun bağlantısı, kanalı ve yükleme tarihi [sources.csv](sources.csv) dosyasındadır. Kaynakların nasıl tespit edildiği ve kaynağı doğrulanamayan 8 video için: [SOURCES.md](SOURCES.md).
* Videolar, uçuşun hızına ve model uçakların görüntüdeki konumlarının değişim hızına göre 3–10 FPS arası değerlerle karelere ayrılmıştır. Dosya adlarından hangi videodan geldikleri görülebilir. Bu veri seti hazırlandıktan sonra yüklenen yeni videoları da gözden geçirmek isteyebilirsiniz.
* Bütün görüntüler drone ya da model uçak üzerinden çekilmiş model uçak görüntüleridir. Kareler uygun ışıkta yakalanmış, ufuk çizgisinin altı ve üstü arasındaki dağılıma dikkat edilmiştir.
* Ufuk çizgisinin altındaki arka planın yarışma alanına (Samsun Çarşamba Havalimanı) benzemesi genelde gözetilmiştir.
* Eğitim/doğrulama ayrımı **kare bazında** yapılmıştır: aynı videodan kareler iki sette de bulunur. Doğrulama skorları bu yüzden iyimser olabilir. Genelleme ölçmek istiyorsanız video bazında yeniden bölmenizi öneririz (`sources.csv` bunun için kullanılabilir).

# Lisans
* **Etiketler, `sources.csv` ve belgeler:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.tr) ([LICENSE-DATA](LICENSE-DATA), resmi metin İngilizcedir)
* **Kod (`tools/`):** [Apache-2.0](LICENSE)
* **Görüntüler:** Kareler, takımın kendi çekimi dışında, YouTube'da herkese açık yayımlanmış videolardan çıkarılmıştır. Bu görüntülerin telif hakları video sahiplerine aittir ve bu repodaki lisanslar görüntüleri kapsamaz. Veri seti araştırma ve eğitim amacıyla paylaşılmaktadır. Görüntüleri ticari amaçla kullanmak veya yeniden yayımlamak için video sahiplerine başvurun. Kaynaklar: [sources.csv](sources.csv). Raporlarınızda kaynak videoları da anmanız rica olunur.
* **Kaldırma talebi:** Görüntülerinizin veri setinden çıkarılmasını istiyorsanız bir issue açın ya da aşağıdaki iletişim yollarından bana ulaşın; ilgili videoya ait kareler kaldırılır.

# Atıf
Bu veri setini bir raporda, makalede veya projede kullandıysanız lütfen atıf verin. GitHub'daki **"Cite this repository"** butonu [CITATION.cff](CITATION.cff) dosyasından APA ve BibTeX biçimlerini üretir.

```bibtex
@misc{kaynakci2023otusucav,
  author       = {Kaynakcı, Enes and {OTUS UCAV Takımı}},
  title        = {{OTUS UCAV Teknofest 2022 Savaşan İHA Veri Seti}},
  year         = {2023},
  howpublished = {\url{https://github.com/ekaynac/Teknofest-SIHA-dataset}},
  note         = {Kaynak videolar: sources.csv}
}
```

Metin içi örnek:
> Kaynakcı, E. ve OTUS UCAV Takımı. (2023). *OTUS UCAV Teknofest 2022 Savaşan İHA Veri Seti*. https://github.com/ekaynac/Teknofest-SIHA-dataset

# Kullanan çalışmalar
Atıf verdiyseniz ya da veri setini kullandıysanız lütfen bize haber verin: [atıf bildirimi formu](../../issues/new?template=atif-bildirimi.yml) ile bir issue açabilir, bu listeye kendi satırınızı ekleyen bir PR gönderebilir ya da bana doğrudan ulaşabilirsiniz.

| Takım / yazar | Çalışma | Yıl |
|---|---|---|
| _Henüz bildirim yok_ | | |

# Tavsiyeler
* Modeli eğitmeden önce veriyi gözden geçirmeli, tanımalısınız.
* Güncellenecek yarışma şartnamesine ve isterlerine göre, kendi yazılım/donanım planınız doğrultusunda bu veri setini süzebilirsiniz.
* Kendi etiketlediğiniz ya da internetten bulduğunuz başka setlerle karıştırabilirsiniz.
* Boş arka plan karelerinin etiket dosyaları boştur. Ayrıca 612 karenin (558 eğitim, 54 doğrulama) etiket dosyası hiç yoktur; YOLO bunları da arka plan olarak sayar, bu karelerin kontrol edilmesi önerilir. Boş etiket dosyalarını bir scriptle sayarak bulabilirsiniz. `tools/analytics.py --labels-root <etiket klasörü>` bu sayımı ve bbox istatistiklerini çıkarır.
* Bu veri setiyle hızlı, küçük bir model eğitip (yolov5s gibi) başka videoları otomatik etiketleyen bir script yazabilirsiniz. Modeliniz ne kadar iyi olursa olsun otomatik etiketlenen verileri her zaman kontrol edin. Modeli kendi çıktılarıyla tekrar eğitirseniz overfitting yaşanabilir. Elle kontrol edin, küçük de olsa düzeltmeler yapın.
* Başka bir sorunuz olursa ya da link kırık çıkarsa bana LinkedIn üzerinden veya e-posta ile ulaşabilirsiniz.

Link: https://drive.google.com/drive/folders/1LCiuzozpEgzTaHTvKu5msNCe9T3KD925?usp=sharing
