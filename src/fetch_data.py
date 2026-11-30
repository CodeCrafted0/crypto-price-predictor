"""Yahoo Finance'ten günlük fiyat verisi indirir."""

from pathlib import Path

import pandas as pd


def fetch_crypto_data(ticker, start, end, path):
    import yfinance as yf

    # end günü hariçtir: henüz kapanmamış bugünün mumu alınmaz.
    df = yf.download(ticker, start=start, end=end, progress=False, auto_adjust=True)
    if df is None or df.empty:
        raise RuntimeError(f"{ticker} için veri indirilemedi.")
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index_label="Date")


def load_prices(path):
    """CSV'yi tarihe göre sıralı okur; bozuk satır varsa sessizce atmaz, hata verir."""
    df = pd.read_csv(path, parse_dates=["Date"]).set_index("Date").sort_index()
    if df.index.has_duplicates:
        raise ValueError("Aynı tarih birden fazla kez geçiyor.")
    if df[["Close", "Volume"]].isna().any().any() or (df["Close"] <= 0).any():
        raise ValueError("Eksik veya geçersiz fiyat/hacim var.")
    return df
