"""H1-H5 istatistiksel testleri."""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from .veri import SURE, HARCAMA, PGSI, IGD, YAS, GELIR, KULLANILABILIR


def h1_mann_whitney(df):
    """H1: Harcayanlar harcamayanlardan daha uzun mu oynuyor? (tek yönlü Mann-Whitney U)."""
    a = df.loc[df[HARCAMA] > 0, SURE].dropna()
    b = df.loc[df[HARCAMA] <= 0, SURE].dropna()
    u, p = stats.mannwhitneyu(a, b, alternative="greater")
    # Rank-biserial korelasyon: r = 2U/(n1*n2) - 1
    rbc = 2 * u / (len(a) * len(b)) - 1
    return {"n_harcayan": len(a), "n_harcamayan": len(b), "U": float(u),
            "p": float(p), "rank_biserial": float(rbc)}


def kendall(x, y):
    """Kendall tau-b ve p değeri (eksik değerler çift olarak atılır)."""
    d = pd.concat([x, y], axis=1).dropna()
    tau, p = stats.kendalltau(d.iloc[:, 0], d.iloc[:, 1])
    return {"n": len(d), "tau": float(tau), "p": float(p)}


def h2_kendall(df):
    """H2: Harcama miktarı ile günlük oynanış süresi arasındaki ilişki."""
    return kendall(df[HARCAMA], df[SURE])


def h3_regresyon(df):
    """H3: Yaş, gelir, kullanılabilir gelir ve IGD kontrol edilirken harcama-süre ilişkisi.

    Çarpık dağılımlı değişkenler log(1+x) ile dönüştürülür; standart hatalar HC3 (dayanıklı).
    """
    d = pd.DataFrame({
        "sure": df[SURE],
        "log_harcama": np.log1p(df[HARCAMA]),
        "yas": df[YAS],
        "log_gelir": np.log1p(df[GELIR].clip(lower=0)),
        "log_kullanilabilir": np.log1p(df[KULLANILABILIR].clip(lower=0)),
        "igd": df[IGD],
    }).dropna()
    X = sm.add_constant(d.drop(columns="sure"))
    model = sm.OLS(d["sure"], X).fit(cov_type="HC3")
    ci = model.conf_int()
    tablo = pd.DataFrame({"beta": model.params, "SE": model.bse, "t": model.tvalues,
                          "p": model.pvalues, "CI_alt": ci[0], "CI_ust": ci[1]})
    return {"n": int(model.nobs), "R2": float(model.rsquared),
            "R2_duzeltilmis": float(model.rsquared_adj), "tablo": tablo}


def h4_pgsi(df):
    """H4: Harcama ile problemli kumar (PGSI) ilişkisi."""
    return kendall(df[HARCAMA], df[PGSI])


def h5_igd(df):
    """H5: Harcama ile aşırı oyun belirtileri (IGD) ilişkisi."""
    return kendall(df[HARCAMA], df[IGD])
