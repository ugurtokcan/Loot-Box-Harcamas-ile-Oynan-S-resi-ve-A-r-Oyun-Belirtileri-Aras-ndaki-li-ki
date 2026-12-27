"""PyTest test senaryoları (5 adet). Çalıştırma: python -m pytest -v"""
import os
import sys

import numpy as np"""PyTest test senaryoları (5 adet). Çalıştırma: python -m pytest -v"""
import os
import sys

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from lootbox_analiz.veri import veri_yukle, ozet_tablo, SURE, HARCAMA, PGSI, IGD, YAS, GELIR, KULLANILABILIR
from lootbox_analiz import hipotezler as h


def ornek_df(**ek):
    d = {SURE: [1.0, 2.0, 3.0, 4.0, 5.0, 6.0], HARCAMA: [0, 0, 0, 10, 20, 30],
         PGSI: [0, 1, 2, 3, 4, 5], IGD: [5, 6, 7, 8, 9, 10], YAS: [20, 25, 30, 35, 40, 45],
         GELIR: [1000, 1200, 1500, 1800, 2000, 2200], KULLANILABILIR: [200, 250, 300, 350, 400, 450]}
    d.update(ek)
    return pd.DataFrame(d)


def csv_yaz(tmp_path, df):
    yol = tmp_path / "veri.csv"
    df.to_csv(yol, index=False)
    return str(yol)


# Senaryo 1: grup ayrımı ve özet tablo
def test_grup_ayrimi_ve_ozet(tmp_path):
    df = veri_yukle(csv_yaz(tmp_path, ornek_df()))
    assert (df["grup"] == "Harcayan").sum() == 3
    assert (df["grup"] == "Harcamayan").sum() == 3
    ozet = ozet_tablo(df)
    assert ozet.loc["Harcayan", "medyan"] == 5.0
    assert ozet.loc["Harcamayan", "ortalama"] == 2.0


# Senaryo 2: eksik sütunda anlamlı hata
def test_eksik_sutun_hata_verir(tmp_path):
    df = ornek_df().drop(columns=[IGD])
    with pytest.raises(ValueError):
        veri_yukle(csv_yaz(tmp_path, df))


# Senaryo 3: Mann-Whitney, elle hesaplanmış örnek (U = 9, rank-biserial = 1,
# tek yönlü kesin p = 1 / C(6,3) = 0,05)
def test_mann_whitney_bilinen_ornek():
    sonuc = h.h1_mann_whitney(ornek_df())
    assert sonuc["U"] == 9.0
    assert sonuc["rank_biserial"] == pytest.approx(1.0)
    assert sonuc["p"] == pytest.approx(1 / 20)


# Senaryo 4: Kendall tau, tam sıralı veride 1; ters sıralı veride -1
def test_kendall_tam_iliski():
    x = pd.Series([1, 2, 3, 4, 5])
    assert h.kendall(x, x)["tau"] == pytest.approx(1.0)
    assert h.kendall(x, x[::-1].reset_index(drop=True))["tau"] == pytest.approx(-1.0)


# Senaryo 5: kimlik sütunu (URN) atılıyor mu
def test_urn_sutunu_atilir(tmp_path):
    df = ornek_df()
    df.insert(0, "URN", range(len(df)))
    sonuc = veri_yukle(csv_yaz(tmp_path, df))
    assert "URN" not in sonuc.columns


# Senaryo 6: sütun adlarındaki gizli boşluklar temizleniyor (gerçek OSF CSV'sinde görüldü)
def test_sutun_adlarindaki_bosluklar_temizlenir(tmp_path):
    df = ornek_df().rename(columns={HARCAMA: HARCAMA + " ", KULLANILABILIR: KULLANILABILIR + " "})
    sonuc = veri_yukle(csv_yaz(tmp_path, df))
    assert HARCAMA in sonuc.columns and KULLANILABILIR in sonuc.columns


# Ek: eksik değerler çiftli atılıyor
def test_kendall_eksik_degeri_atar():
    x = pd.Series([1, 2, 3, np.nan])
    y = pd.Series([1, 2, 3, 4])
    assert h.kendall(x, y)["n"] == 3

import pandas as pd
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from lootbox_analiz.veri import veri_yukle, ozet_tablo, SURE, HARCAMA, PGSI, IGD, YAS, GELIR, KULLANILABILIR
from lootbox_analiz import hipotezler as h


def ornek_df(**ek):
    d = {SURE: [1.0, 2.0, 3.0, 4.0, 5.0, 6.0], HARCAMA: [0, 0, 0, 10, 20, 30],
         PGSI: [0, 1, 2, 3, 4, 5], IGD: [5, 6, 7, 8, 9, 10], YAS: [20, 25, 30, 35, 40, 45],
         GELIR: [1000, 1200, 1500, 1800, 2000, 2200], KULLANILABILIR: [200, 250, 300, 350, 400, 450]}
    d.update(ek)
    return pd.DataFrame(d)


def csv_yaz(tmp_path, df):
    yol = tmp_path / "veri.csv"
    df.to_csv(yol, index=False)
    return str(yol)


# Senaryo 1: grup ayrımı ve özet tablo
def test_grup_ayrimi_ve_ozet(tmp_path):
    df = veri_yukle(csv_yaz(tmp_path, ornek_df()))
    assert (df["grup"] == "Harcayan").sum() == 3
    assert (df["grup"] == "Harcamayan").sum() == 3
    ozet = ozet_tablo(df)
    assert ozet.loc["Harcayan", "medyan"] == 5.0
    assert ozet.loc["Harcamayan", "ortalama"] == 2.0


# Senaryo 2: eksik sütunda anlamlı hata
def test_eksik_sutun_hata_verir(tmp_path):
    df = ornek_df().drop(columns=[IGD])
    with pytest.raises(ValueError):
        veri_yukle(csv_yaz(tmp_path, df))


# Senaryo 3: Mann-Whitney, elle hesaplanmış örnek (U = 9, rank-biserial = 1,
# tek yönlü kesin p = 1 / C(6,3) = 0,05)
def test_mann_whitney_bilinen_ornek():
    sonuc = h.h1_mann_whitney(ornek_df())
    assert sonuc["U"] == 9.0
    assert sonuc["rank_biserial"] == pytest.approx(1.0)
    assert sonuc["p"] == pytest.approx(1 / 20)


# Senaryo 4: Kendall tau, tam sıralı veride 1; ters sıralı veride -1
def test_kendall_tam_iliski():
    x = pd.Series([1, 2, 3, 4, 5])
    assert h.kendall(x, x)["tau"] == pytest.approx(1.0)
    assert h.kendall(x, x[::-1].reset_index(drop=True))["tau"] == pytest.approx(-1.0)


# Senaryo 5: kimlik sütunu (URN) atılıyor mu
def test_urn_sutunu_atilir(tmp_path):
    df = ornek_df()
    df.insert(0, "URN", range(len(df)))
    sonuc = veri_yukle(csv_yaz(tmp_path, df))
    assert "URN" not in sonuc.columns


# Ek: eksik değerler çiftli atılıyor
def test_kendall_eksik_degeri_atar():
    x = pd.Series([1, 2, 3, np.nan])
    y = pd.Series([1, 2, 3, 4])
    assert h.kendall(x, y)["n"] == 3
