# Bitcoin Fiyat Analizi ve Tahmin Denemesi

Günlük Bitcoin verisini indirir, grafiklerini çizer ve basit bir doğrusal regresyonun **"yarın = bugün"** tahminini geçip geçemediğini dürüstçe ölçer.

> **English:** Downloads daily BTC data and tests whether a simple linear regression beats the naive "tomorrow = today" forecast, using a chronological split with no look-ahead. It essentially does not — and the README says so.

> ⚠️ Öğrenme projesidir, yatırım tavsiyesi değildir.

## Sonuç

2021-01-01 – 2025-06-28 verisi; eğitim ilk %80, test son %20 (2024-08-07 – 2025-06-27, 325 gün):

| Ölçü | Model | Kıyas |
|---|---|---|
| Ortalama mutlak hata | 1.529,01 USD | 1.533,50 USD (yarın = bugün) |
| Yön isabeti | %50,5 | %52,3 (hep en sık görülen yön) |

**Yorum:** Hata farkı çok küçük, yön isabeti kıyasın altında. Bu özelliklerle model işe yarar bir tahmin gücü göstermiyor.

Yeniden üretmek için: `python main.py --end 2025-06-29`. Yahoo geçmiş veriyi güncellerse sayılar biraz değişebilir.

![Bitcoin kapanış fiyatı](charts/price_chart.png)
![Günlük getiri dağılımı](charts/returns_histogram.png)

## Nasıl çalışır?

1. `src/fetch_data.py`: Yahoo Finance'ten günlük veriyi indirir; eksik veya bozuk satırda durur.
2. `src/preprocess.py`: yalnız o gün bilinen veriden özellik çıkarır (1 ve 7 günlük getiri, 14 günlük oynaklık, hacim değişimi). Hedef, ertesi günün getirisidir.
3. `src/model.py`: geçmişle eğitir, gelecekte sınar; saf tahminle karşılaştırır.
4. `src/visualize.py`: grafikleri `charts/` klasörüne yazar.

İlk sürümde model, kapanış fiyatını **aynı günün** hacminden, karıştırılmış veriyle tahmin ediyordu; yani tahmin değildi. Bu sürümde düzeltildi ve testle korunuyor (`test_ozellikler_gelecegi_gormez`).

## Kurulum (Windows PowerShell)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

İndirilen veriyle internetsiz: `python main.py --offline`

## Test

```powershell
pip install pytest
python -m pytest
```

Fiyat verisi depoya konmaz; çalıştırınca `data/` altına iner.

## Lisans

[MIT](LICENSE)
