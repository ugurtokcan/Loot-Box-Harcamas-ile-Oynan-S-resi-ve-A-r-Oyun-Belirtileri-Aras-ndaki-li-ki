"""Komut satırı: python analiz.py --csv LootboxOSFdata.csv --cikti ciktilar"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from lootbox_analiz.veri import veri_yukle, ozet_tablo, SURE, HARCAMA
from lootbox_analiz import hipotezler as h


def calistir(csv_yolu, cikti_dizini):
    os.makedirs(cikti_dizini, exist_ok=True)
    df = veri_yukle(csv_yolu)

    ozet = ozet_tablo(df)
    ozet.to_csv(os.path.join(cikti_dizini, "ozet_tablo.csv"), encoding="utf-8")

    r1, r2, r3, r4, r5 = (h.h1_mann_whitney(df), h.h2_kendall(df), h.h3_regresyon(df),
                          h.h4_pgsi(df), h.h5_igd(df))
    r3["tablo"].round(4).to_csv(os.path.join(cikti_dizini, "h3_regresyon.csv"), encoding="utf-8")
    sonuc = {"H1": r1, "H2": r2, "H3": {k: v for k, v in r3.items() if k != "tablo"},
             "H4": r4, "H5": r5}
    with open(os.path.join(cikti_dizini, "sonuclar.json"), "w", encoding="utf-8") as f:
        json.dump(sonuc, f, indent=2, ensure_ascii=False)

    fig, ax = plt.subplots(figsize=(6, 4))
    gruplar = ["Harcamayan", "Harcayan"]
    ax.boxplot([df.loc[df["grup"] == g, SURE].dropna() for g in gruplar])
    ax.set_xticklabels(gruplar)
    ax.set_ylabel("Günlük oynanış süresi (saat)")
    ax.set_title("Loot box harcamasına göre günlük oynanış süresi")
    fig.tight_layout()
    fig.savefig(os.path.join(cikti_dizini, "kutu_grafigi.png"), dpi=200)
    plt.close(fig)
    return ozet, sonuc, r3["tablo"]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True, help="OSF'den indirilen LootboxOSFdata.csv yolu")
    ap.add_argument("--cikti", default="ciktilar")
    a = ap.parse_args()
    ozet, sonuc, tablo = calistir(a.csv, a.cikti)
    print(ozet, "\n")
    print(json.dumps(sonuc, indent=2, ensure_ascii=False), "\n")
    print(tablo.round(4))
