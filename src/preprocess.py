"""Özellik çıkarımı: yalnızca o gün bilinen veriden ertesi günün getirisi."""

import numpy as np
import pandas as pd

FEATURES = ["return_1d", "return_7d", "volatility_14d", "volume_change"]


def make_features(prices):
    returns = prices["Close"].pct_change()
    df = pd.DataFrame(
        {
            "return_1d": returns,
            "return_7d": prices["Close"].pct_change(7),
            "volatility_14d": returns.rolling(14).std(),
            "volume_change": np.log(prices["Volume"] / prices["Volume"].rolling(7).mean()),
            "close": prices["Close"],
            # Hedef: ertesi günün getirisi (son günün hedefi bilinmez, atılır)
            "target": returns.shift(-1),
        }
    )
    return df.replace([np.inf, -np.inf], np.nan).dropna()
