[README.md](https://github.com/user-attachments/files/36924318/README.md)
# Loot Box Harcaması ve Oynanış Süresi İlişkisi

Bu proje, dijital oyunlardaki **loot box** (rastgele ödül kutusu) harcaması ile oyuncuların **günlük oynanış süresi** ve **aşırı oyun belirtileri** arasındaki ilişkiyi incelemektedir. Çalışmada yeni veri toplanmaz; daha önce yayımlanmış açık erişimli bir anket verisi Python ile ikincil analize tabi tutulur ve bulgular literatürdeki çalışmalarla kıyaslanır.

Bağlantılar: [Google Colab not defteri](https://colab.research.google.com/drive/1LRVrBwoAgUSFyDh3-xxNLihFjLF2CZ3f?usp=sharing) · [Veri kaynağı (OSF)](https://osf.io/2zhrm)

## Araştırma soruları ve hipotezler

| Kod | Hipotez | Test |
|---|---|---|
| H1 | Loot box'a para harcayan oyuncuların günlük oyun süresi, harcamayanlardan yüksektir. | Mann-Whitney U |
| H2 | Loot box harcaması ile günlük oyun süresi arasında pozitif bir ilişki vardır. | Kendall tau-b |
| H3 | Bu ilişki, yaş, gelir, kullanılabilir gelir ve aşırı oyun skoru kontrol edildiğinde de sürer. | Çoklu doğrusal regresyon (HC3) |
| H4 | Loot box harcaması ile problemli kumar skoru arasında pozitif ilişki vardır. | Kendall tau-b |
| H5 | Loot box harcaması ile aşırı oyun skoru arasında pozitif ilişki vardır. | Kendall tau-b |

H1–H3 projenin yeni katkısıdır (oynanış süresi); H4–H5 ise bulguların literatürle kıyaslanmasını sağlar. Veri kesitsel ve öz bildirime dayalı olduğu için sonuçlar **ilişki** olarak yorumlanır, nedensellik iddia edilmez.

## Sonuçlar

| Hipotez | Sonuç | Karar |
|---|---|---|
| H1 | Harcayan 1.087 kişi (medyan 2,0 saat), harcamayan 1.641 kişi (medyan 1,5 saat); U = 1.119.318,5; p < 0,001; rank-biserial r = 0,255 | Desteklendi |
| H2 | Kendall τ = 0,199; p < 0,001 (n = 2.728) | Desteklendi |
| H3 | Harcama (log) için β = 0,230; p < 0,001; R² = 0,051 (düzeltilmiş 0,050) | Desteklendi |
| H4 | Kendall τ = 0,201; p < 0,001 (n = 2.727) | Desteklendi |
| H5 | Kendall τ = 0,105; p < 0,001 (n = 2.728) | Desteklendi (H4'ten zayıf) |

Etchells vd. (2022) ön baskısında harcama ile problemli kumar ve aşırı oyun arasındaki Kendall korelasyonları 0,201 ve 0,105 olarak raporlanmıştır; bu projedeki değerler bunlarla örtüşmektedir. Bu bir bağımsız replikasyon değil, aynı veri üzerinde yapılan doğrulamadır. Ayrıntılar proje makalesindedir.

Örnek çıktılar `ciktilar/` klasöründedir (`ozet_tablo.csv`, `sonuclar.json`, `h3_regresyon.csv`, `kutu_grafigi.png`, `pytest_ciktisi.txt`).

![Günlük oyun süresi kutu grafiği](ciktilar/kutu_grafigi.png)

## Veri kaynağı

Etchells, Morgan ve Quintana (2022) tarafından toplanan ve OSF'de açık erişime sunulan anket verisi kullanılmaktadır (2.728 oyuncu, 51 ülke, Ekim 2020 – Mayıs 2021).

- OSF: https://osf.io/2zhrm
- DOI: 10.17605/OSF.IO/2ZHRM

OSF sayfasında veri için lisans belirtilmediğinden **ham veri bu depoda bulunmaz**. Analiz için `LootboxOSFdata.csv` dosyasını OSF'den kendiniz indirmeniz gerekir. Katılımcı kimlik numarası sütunu (`URN`) analiz öncesinde veriden çıkarılır; katılımcıları tanımlamaya yönelik hiçbir işlem yapılmaz.

## Kurulum ve çalıştırma

**Gereksinimler:** Python 3 (Google Colab'da Python 3.13 ile test edilmiştir).

```bash
git clone https://github.com/ugurtokcan/Loot-Box-Harcamas-ile-Oynan-S-resi-ve-A-r-Oyun-Belirtileri-Aras-ndaki-li-ki
cd Loot-Box-Harcamas-ile-Oynan-S-resi-ve-A-r-Oyun-Belirtileri-Aras-ndaki-li-ki
pip install -r requirements.txt
```

`LootboxOSFdata.csv` dosyasını OSF'den indirdikten sonra analizi çalıştırın:

```bash
python analiz.py --csv LootboxOSFdata.csv --cikti ciktilar
```

Program özet tabloyu, H1–H5 sonuçlarını ve regresyon tablosunu ekrana yazar; ayrıca çıktı klasörüne `ozet_tablo.csv`, `sonuclar.json`, `h3_regresyon.csv` ve `kutu_grafigi.png` dosyalarını kaydeder.

### Google Colab ile çalıştırma

1. [Not defterini](https://colab.research.google.com/drive/1LRVrBwoAgUSFyDh3-xxNLihFjLF2CZ3f?usp=sharing) Google Colab'da açın.
2. **Çalışma zamanı → Tümünü çalıştır**'ı seçin.
3. İlk hücre istediğinde OSF'den indirdiğiniz `LootboxOSFdata.csv` dosyasını seçin.

Not defteri özet tabloyu ve kutu grafiğini üretir, ardından bu depoyu indirerek `analiz.py` ile H1–H5 analizlerini ve PyTest testlerini çalıştırır.

## Kullanılan kütüphaneler

| Kütüphane | Kullanım amacı |
|---|---|
| pandas, numpy | Veri okuma, hazırlama ve özetleme |
| scipy | Mann-Whitney U ve Kendall tau testleri |
| statsmodels | Çoklu doğrusal regresyon (HC3 dayanıklı standart hatalar) |
| matplotlib | Kutu grafiği |
| pytest | Yazılım testleri |

## Yazılım testleri

Testler PyTest ile yazılmıştır (`tests/test_analiz.py`, 7 test). Çalıştırmak için:

```bash
python -m pytest -v
```

| Senaryo | Beklenen sonuç |
|---|---|
| Grup ayrımı ve özet tablo | 3 harcayan, 3 harcamayan; medyan ve ortalama doğru |
| Eksik sütun | `ValueError` fırlatılır |
| Mann-Whitney U (bilinen örnek) | U = 9, rank-biserial = 1, p = 0,05 |
| Kendall tau | Tam sıralı veride +1, ters sıralıda −1 |
| `URN` sütunu | Veriden çıkarılır |
| Sütun adlarında gizli boşluk | Boşluklar temizlenir (gerçek OSF CSV'sinde karşılaşılan hata) |
| Eksik değerli Kendall hesabı | Eksik satırlar çift olarak atılır |

Örnek test çıktısı: `ciktilar/pytest_ciktisi.txt`.

## Literatür

- **Etchells, P. J., Morgan, A. L. ve Quintana, D. S. (2022).** Loot box spending is associated with problem gambling but not mental wellbeing. *Royal Society Open Science, 9*(8), 220111. https://doi.org/10.1098/rsos.220111
  Loot box harcamasının problemli kumar ve aşırı oyun belirtileriyle ilişkili olduğunu, ruhsal iyi oluş ve psikolojik sıkıntıyla ilişkili olmadığını bulmuştur. Projenin ana veri kaynağıdır.
- **Zendle, D. ve Cairns, P. (2018).** Video game loot boxes are linked to problem gambling: Results of a large-scale survey. *PLOS ONE, 13*(11), e0206767. https://doi.org/10.1371/journal.pone.0206767
  7.422 oyunculuk bir anketle loot box harcaması ile problemli kumar arasındaki ilişkiyi göstermiştir.
- **Zendle, D. ve Cairns, P. (2019).** Loot boxes are again linked to problem gambling: Results of a replication study. *PLOS ONE, 14*(3), e0213194. https://doi.org/10.1371/journal.pone.0213194
  1.172 oyunculuk bir replikasyon çalışmasıyla aynı ilişkiyi yeniden bulmuştur.
- **Drummond, A., Sauer, J. D., Ferguson, C. J. ve Hall, L. C. (2020).** The relationship between problem gambling, excessive gaming, psychological distress and spending on loot boxes in Aotearoa New Zealand, Australia, and the United States: A cross-national survey. *PLOS ONE, 15*(3), e0230378. https://doi.org/10.1371/journal.pone.0230378
  1.049 katılımcıyla, problemli kumar belirtisi olan oyuncuların loot box'lara daha fazla harcama yaptığını bulmuştur.
- **Garea, S. S., Drummond, A., Sauer, J. D., Hall, L. C. ve Williams, M. N. (2021).** Meta-analysis of the relationship between problem gambling, excessive gaming and loot box spending. *International Gambling Studies, 21*(3), 460-479.
  Problemli kumar, aşırı oyun ve loot box harcaması arasındaki ilişkiyi meta-analizle incelemiştir.

## UML diyagramları

Diyagramlar yazılımın güncel durumunu yansıtır.

### 1. Use Case Diyagramı (Kullanım Durumu)

![Use Case Diyagramı](docs/diagrams/01_use_case_diyagrami.png)

Sistemin iki aktörü vardır: araştırmacı veriyi yükler, hazırlar, hipotez testlerini yapar ve yazılım testlerini çalıştırır; sonuçlara erişen kişi (öğretim üyesi) özet tabloyu, grafiği ve hipotez sonuçlarını inceler. OSF veriyi sağlayan, yayımlanmış çalışmalar ise bulguların karşılaştırıldığı dış sistemlerdir.

### 2. Activity Diyagramı (Etkinlik)

![Activity Diyagramı](docs/diagrams/02_activity_diyagrami.png)

Diyagram, `analiz.py` akışını gösterir: CSV yüklenir, gerekli sütunlar kontrol edilir (eksikse hata verilir), `URN` çıkarılıp gruplar oluşturulur ve özet tablo üretilir. Hipotez testleri ile kutu grafiği paralel çalışır. İlişkinin anlamlı olup olmadığına göre yorum yapılır, bulgular literatürle karşılaştırılır ve sonuçlar kaydedilir.

### 3. Class Diyagramı (Sınıf)

![Class Diyagramı](docs/diagrams/03_class_diyagrami.png)

Kod fonksiyon tabanlı olduğundan sınıflar Python modülleridir: `veri` (yükleme ve hazırlama), `hipotezler` (H1–H5 testleri) ve `analiz` (bunları çağırıp çıktı üreten program). `hipotezler`, `veri` modülündeki sütun sabitlerini kullanır. `test_analiz` iki modülü de test eder.

## Klasör yapısı

```
.
├── README.md
├── analiz.py                 # komut satırı programı
├── requirements.txt          # gerekli kütüphaneler
├── src/
│   └── lootbox_analiz/
│       ├── __init__.py
│       ├── veri.py           # veri yükleme ve hazırlama
│       └── hipotezler.py     # H1-H5 testleri
├── tests/
│   └── test_analiz.py        # PyTest testleri
├── ciktilar/                 # örnek çıktılar
├── notebooks/
│   └── lootbox_oyun_suresi_grafik.ipynb
└── docs/
    └── diagrams/
        ├── 01_use_case_diyagrami.png
        ├── 02_activity_diyagrami.png
        └── 03_class_diyagrami.png
```
