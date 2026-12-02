"""Generate ANALYTICS.md for the dataset.

Usage:
  python tools/analytics.py --sources sources.csv [--labels-root PATH/TO/FinalDataset/labels] > ANALYTICS.md

Frame counts come from sources.csv (built from the dataset file listing).
If --labels-root is given, YOLO label statistics (objects per frame, empty frames,
bbox size) are added. Label files are expected under <root>/training and <root>/validation.
"""
import argparse
import csv
import os
import statistics
import sys
from collections import Counter, defaultdict

SIZE_BUCKETS = [(0.0, 0.0005, "çok küçük (<%0.05 alan)"), (0.0005, 0.005, "küçük (%0.05–%0.5)"),
                (0.005, 0.05, "orta (%0.5–%5)"), (0.05, 1.01, "büyük (>%5)")]


def load_sources(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        sys.exit(f"{path} is empty")
    for r in rows:
        r["train_frames"], r["val_frames"] = int(r["train_frames"]), int(r["val_frames"])
    return rows


def pct(a, b):
    return f"{100 * a / b:.1f}%" if b else "-"


def frame_section(rows):
    total = sum(r["train_frames"] + r["val_frames"] for r in rows)
    tr = sum(r["train_frames"] for r in rows)
    va = sum(r["val_frames"] for r in rows)
    conf = [r for r in rows if r["status"] == "confirmed"]
    conf_frames = sum(r["train_frames"] + r["val_frames"] for r in conf)
    out = ["## Genel", "",
           "| | Değer |", "|---|---|",
           f"| Kaynak video | {len(rows)} |",
           f"| Toplam kare | {total:,} |",
           f"| Eğitim / doğrulama | {tr:,} / {va:,} ({pct(va, total)} doğrulama) |",
           f"| Kaynağı doğrulanan video | {len(conf)} / {len(rows)} |",
           f"| Kaynağı doğrulanan karelerin oranı | {pct(conf_frames, total)} |",
           "",
           "Not: doğrulama ayrımı video bazında değil kare bazında yapılmıştır; aynı videodan kareler hem eğitim hem doğrulama setinde bulunur. "
           "Doğrulama skorları bu nedenle iyimser olabilir.", ""]
    ch = defaultdict(lambda: [0, 0])
    for r in rows:
        k = r["channel"] or "Kaynağı bulunamadı"
        ch[k][0] += 1
        ch[k][1] += r["train_frames"] + r["val_frames"]
    out += ["## Kanallara göre dağılım", "", "| Kanal | Video | Kare | Pay |", "|---|---:|---:|---:|"]
    for k, (v, f) in sorted(ch.items(), key=lambda x: -x[1][1]):
        out.append(f"| {k} | {v} | {f:,} | {pct(f, total)} |")
    out += ["", "## Videolara göre dağılım", "",
            "| Veri setindeki ad | Eğitim | Doğrulama | Kanal | Yükleme tarihi |", "|---|---:|---:|---|---|"]
    for r in sorted(rows, key=lambda r: -(r["train_frames"] + r["val_frames"])):
        out.append(f"| {r['dataset_video_name']} | {r['train_frames']} | {r['val_frames']} | {r['channel'] or '—'} | {r['upload_date'] or '—'} |")
    years = Counter((r["upload_date"] or "")[:4] for r in conf)
    out += ["", "## Kaynak videoların yüklenme yılı", "", "| Yıl | Video |", "|---|---:|"]
    out += [f"| {y} | {n} |" for y, n in sorted(years.items())]
    return out


def label_section(root):
    out = ["", "## Etiket istatistikleri", ""]
    for split in ("training", "validation"):
        d = os.path.join(root, split)
        if not os.path.isdir(d):
            out.append(f"- `{split}` klasörü bulunamadı: {d}")
            continue
        per_frame, areas, classes, bad = [], [], Counter(), 0
        for name in os.listdir(d):
            if not name.endswith(".txt"):
                continue
            n = 0
            with open(os.path.join(d, name), encoding="utf-8") as fh:
                for line in fh:
                    p = line.split()
                    if not p:
                        continue
                    if len(p) != 5:
                        bad += 1
                        continue
                    classes[p[0]] += 1
                    areas.append(float(p[3]) * float(p[4]))
                    n += 1
            per_frame.append(n)
        if not per_frame:
            out.append(f"- `{split}`: etiket dosyası yok")
            continue
        empty = sum(1 for n in per_frame if n == 0)
        out += [f"### {split}", "", "| | Değer |", "|---|---|",
                f"| Etiket dosyası | {len(per_frame):,} |",
                f"| Boş (arka plan) kare | {empty:,} ({pct(empty, len(per_frame))}) |",
                f"| Toplam nesne | {len(areas):,} |",
                f"| Kare başına nesne (ort.) | {statistics.mean(per_frame):.2f} |",
                f"| Sınıflar | {dict(classes)} |",
                f"| Hatalı satır | {bad} |",
                f"| Bbox alanı medyanı (görüntünün oranı) | {statistics.median(areas):.4%} |" if areas else "| Bbox | - |",
                "", "| Bbox boyutu | Adet | Pay |", "|---|---:|---:|"]
        for lo, hi, label in SIZE_BUCKETS:
            c = sum(1 for a in areas if lo <= a < hi)
            out.append(f"| {label} | {c:,} | {pct(c, len(areas))} |")
        out.append("")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", default="sources.csv")
    ap.add_argument("--labels-root")
    a = ap.parse_args()
    lines = ["# Veri seti analitiği", "", "_Bu dosya `tools/analytics.py` ile üretilmiştir._", ""]
    lines += frame_section(load_sources(a.sources))
    if a.labels_root:
        lines += label_section(a.labels_root)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
