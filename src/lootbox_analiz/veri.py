"""Veri yükleme ve hazırlama (Etchells, Morgan & Quintana 2022, OSF: osf.io/2zhrm)."""
import numpy as np
import pandas as pd

SURE = "Time spent gaming per day (hours)"
HARCAMA = "Lootbox spend""""Veri yükleme ve hazırlama (Etchells, Morgan & Quintana 2022, OSF: osf.io/2zhrm)."""
import numpy as np
import pandas as pd

SURE = "Time spent gaming per day (hours)"
HARCAMA = "Lootbox spend"
PGSI = "PGSI score"
IGD = "IGD"
YAS = "Age"
GELIR = "Monthly Income"
KULLANILABILIR = "Disposable income"

GEREKLI_SUTUNLAR = [SURE, HARCAMA, PGSI, IGD, YAS, GELIR, KULLANILABILIR]


def veri_yukle(dosya_yolu):
    """CSV dosyasını okur, katılımcı kimlik sütununu (URN) çıkarır ve grup sütunu ekler."""
    df = pd.read_csv(dosya_yolu)
    # OSF CSV dosyasında sütun adlarının sonunda gizli boşluklar olabilir
    df.columns = df.columns.str.strip()
    eksik = [s for s in GEREKLI_SUTUNLAR if s not in df.columns]
    if eksik:
        raise ValueError(f"Beklenen sütunlar bulunamadı: {eksik}")
    if "URN" in df.columns:
        df = df.drop(columns=["URN"])
    df = df.copy()
    df["grup"] = np.where(df[HARCAMA] > 0, "Harcayan", "Harcamayan")
    return df


def ozet_tablo(df):
    """Gruplara göre oynanış süresi özeti (n, ortalama, medyan, Q1, Q3)."""
    g = df.groupby("grup")[SURE]
    return pd.DataFrame({
        "n": g.count(),
        "ortalama": g.mean(),
        "medyan": g.median(),
        "Q1": g.quantile(0.25),
        "Q3": g.quantile(0.75),
    }).round(2)

PGSI = "PGSI score"
IGD = "IGD"
YAS = "Age"
GELIR = "Monthly Income"
KULLANILABILIR = "Disposable income"

GEREKLI_SUTUNLAR = [SURE, HARCAMA, PGSI, IGD, YAS, GELIR, KULLANILABILIR]


def veri_yukle(dosya_yolu):
    """CSV dosyasını okur, katılımcı kimlik sütununu (URN) çıkarır ve grup sütunu ekler."""
    df = pd.read_csv(dosya_yolu)
    eksik = [s for s in GEREKLI_SUTUNLAR if s not in df.columns]
    if eksik:
        raise ValueError(f"Beklenen sütunlar bulunamadı: {eksik}")
    if "URN" in df.columns:
        df = df.drop(columns=["URN"])
    df = df.copy()
    df["grup"] = np.where(df[HARCAMA] > 0, "Harcayan", "Harcamayan")
    return df


def ozet_tablo(df):
    """Gruplara göre oynanış süresi özeti (n, ortalama, medyan, Q1, Q3)."""
    g = df.groupby("grup")[SURE]
    return pd.DataFrame({
        "n": g.count(),
        "ortalama": g.mean(),
        "medyan": g.median(),
        "Q1": g.quantile(0.25),
        "Q3": g.quantile(0.75),
    }).round(2)
