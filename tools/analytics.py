"""Veri seti için ANALYTICS.md üretir.

Kullanım:
  python tools/analytics.py --sources sources.csv [--labels-root FinalDataset/labels] > ANALYTICS.md

Kare sayıları sources.csv dosyasından okunur (veri setindeki dosya listesinden üretilmiştir).
--labels-root verilirse YOLO etiket istatistikleri (kare başına nesne, boş kareler, bbox boyutu)
eklenir. Etiket dosyaları <root>/training ve <root>/validation altında beklenir.
"""
import argparse
import csv
import os
import statistics
import sys
from collections import Counter, defaultdict

KAYNAGI_BILINEN = {"dogrulandi", "ekip_cekimi"}
DURUM_ETIKETI = {
    "dogrulandi": "doğrulandı",
    "ekip_cekimi": "ekip çekimi",
    "tahmini": "tahmini",
    "bulunamadi": "bulunamadı",
}
BBOX_ARALIKLARI = [
    (0.0, 0.0005, "çok küçük (<%0,05 alan)"),
    (0.0005, 0.005, "küçük (%0,05–%0,5)"),
    (0.005, 0.05, "orta (%0,5–%5)"),
    (0.05, 1.01, "büyük (>%5)"),
]


def kaynaklari_oku(yol):
    with open(yol, newline="", encoding="utf-8") as fh:
        satirlar = list(csv.DictReader(fh))
    if not satirlar:
        sys.exit(f"{yol} boş")
    for s in satirlar:
        if s["durum"] not in DURUM_ETIKETI:
            sys.exit(f"Bilinmeyen durum: {s['durum']} ({s['veri_seti_video_adi']})")
        s["egitim_kare"], s["dogrulama_kare"] = int(s["egitim_kare"]), int(s["dogrulama_kare"])
    return satirlar


def oran(a, b):
    return f"%{100 * a / b:.1f}".replace(".", ",") if b else "-"


def sayi(n):
    return f"{n:,}".replace(",", ".")


def ondalik(x, basamak=2):
    return f"{x:.{basamak}f}".replace(".", ",")


def kare(s):
    return s["egitim_kare"] + s["dogrulama_kare"]


def kanal_adi(s):
    if s["durum"] == "tahmini":
        return f"{s['kanal']} (tahmini)"
    return s["kanal"] or "Kaynağı bulunamadı"


def kare_bolumu(satirlar):
    toplam = sum(kare(s) for s in satirlar)
    egitim = sum(s["egitim_kare"] for s in satirlar)
    dogrulama = sum(s["dogrulama_kare"] for s in satirlar)
    durumlar = defaultdict(lambda: [0, 0])
    for s in satirlar:
        durumlar[s["durum"]][0] += 1
        durumlar[s["durum"]][1] += kare(s)
    bilinen = sum(durumlar[d][1] for d in KAYNAGI_BILINEN)
    cikti = [
        "## Genel", "",
        "| | Değer |", "|---|---|",
        f"| Kaynak video | {len(satirlar)} |",
        f"| Toplam kare | {sayi(toplam)} |",
        f"| Eğitim / doğrulama | {sayi(egitim)} / {sayi(dogrulama)} ({oran(dogrulama, toplam)} doğrulama) |",
        f"| Kaynağı bilinen karelerin oranı | {oran(bilinen, toplam)} |",
        "",
        "Not: Eğitim/doğrulama ayrımı video bazında değil kare bazında yapılmıştır. Aynı videodan kareler iki sette de bulunur, "
        "bu yüzden doğrulama skorları iyimser çıkabilir.", "",
        "## Kaynak durumu", "", "| Durum | Video | Kare | Pay |", "|---|---:|---:|---:|",
    ]
    for d in DURUM_ETIKETI:
        if d in durumlar:
            v, f = durumlar[d]
            cikti.append(f"| {DURUM_ETIKETI[d]} | {v} | {sayi(f)} | {oran(f, toplam)} |")
    kanallar = defaultdict(lambda: [0, 0])
    for s in satirlar:
        kanallar[kanal_adi(s)][0] += 1
        kanallar[kanal_adi(s)][1] += kare(s)
    cikti += ["", "## Kanallara göre dağılım", "", "| Kanal | Video | Kare | Pay |", "|---|---:|---:|---:|"]
    for k, (v, f) in sorted(kanallar.items(), key=lambda x: -x[1][1]):
        cikti.append(f"| {k} | {v} | {sayi(f)} | {oran(f, toplam)} |")
    cikti += ["", "## Videolara göre dağılım", "",
              "| Veri setindeki ad | Eğitim | Doğrulama | Kanal | Durum | Yükleme tarihi |",
              "|---|---:|---:|---|---|---|"]
    for s in sorted(satirlar, key=lambda s: -kare(s)):
        cikti.append(
            f"| {s['veri_seti_video_adi']} | {s['egitim_kare']} | {s['dogrulama_kare']} | "
            f"{s['kanal'] or '—'} | {DURUM_ETIKETI[s['durum']]} | {s['yukleme_tarihi'] or '—'} |"
        )
    yillar = Counter(s["yukleme_tarihi"][:4] for s in satirlar if s["durum"] == "dogrulandi")
    cikti += ["", "## Doğrulanan videoların yüklenme yılı", "", "| Yıl | Video |", "|---|---:|"]
    cikti += [f"| {y} | {n} |" for y, n in sorted(yillar.items())]
    return cikti


def etiket_bolumu(kok):
    cikti = ["", "## Etiket istatistikleri", ""]
    for bolum in ("training", "validation"):
        d = os.path.join(kok, bolum)
        if not os.path.isdir(d):
            print(f"Uyarı: {d} bulunamadı", file=sys.stderr)
            cikti.append(f"- `{bolum}`: hesaplanmadı")
            continue
        kare_basina, alanlar, siniflar, hatali = [], [], Counter(), 0
        for ad in os.listdir(d):
            if not ad.endswith(".txt"):
                continue
            n = 0
            with open(os.path.join(d, ad), encoding="utf-8") as fh:
                for satir in fh:
                    p = satir.split()
                    if not p:
                        continue
                    if len(p) != 5:
                        hatali += 1
                        continue
                    siniflar[p[0]] += 1
                    alanlar.append(float(p[3]) * float(p[4]))
                    n += 1
            kare_basina.append(n)
        if not kare_basina:
            cikti.append(f"- `{bolum}`: etiket dosyası yok")
            continue
        bos = sum(1 for n in kare_basina if n == 0)
        cikti += [
            f"### {bolum}", "", "| | Değer |", "|---|---|",
            f"| Etiket dosyası | {sayi(len(kare_basina))} |",
            f"| Boş (arka plan) etiket dosyası | {sayi(bos)} ({oran(bos, len(kare_basina))}) |",
            f"| Toplam nesne | {sayi(len(alanlar))} |",
            f"| Kare başına nesne (ort.) | {ondalik(statistics.mean(kare_basina))} |",
            f"| Sınıflar | {dict(siniflar)} |",
            f"| Hatalı satır | {hatali} |",
        ]
        if alanlar:
            medyan = f"%{100 * statistics.median(alanlar):.2f}".replace(".", ",")
            cikti.append(f"| Bbox alanı medyanı (görüntüye oranı) | {medyan} |")
        cikti += ["", "| Bbox boyutu | Adet | Pay |", "|---|---:|---:|"]
        for alt, ust, ad in BBOX_ARALIKLARI:
            c = sum(1 for a in alanlar if alt <= a < ust)
            cikti.append(f"| {ad} | {sayi(c)} | {oran(c, len(alanlar))} |")
        cikti.append("")
    return cikti


def main():
    ap = argparse.ArgumentParser(description="Veri seti analitiği üretir.")
    ap.add_argument("--sources", default="sources.csv")
    ap.add_argument("--labels-root")
    ap.add_argument("--not", dest="ek_not", help="Etiket bölümünün başına eklenecek not")
    a = ap.parse_args()
    satirlar = ["# Veri seti analitiği", "", "_Bu dosya `tools/analytics.py` ile üretilmiştir._", ""]
    satirlar += kare_bolumu(kaynaklari_oku(a.sources))
    if a.labels_root:
        etiket = etiket_bolumu(a.labels_root)
        if a.ek_not:
            etiket[3:3] = [a.ek_not, ""]
        satirlar += etiket
    print("\n".join(satirlar))


if __name__ == "__main__":
    main()
