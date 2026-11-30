"""Doğrusal regresyon ve saf tahminle karşılaştırma."""

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from src.preprocess import FEATURES


def time_split(df, test_ratio=0.2):
    """Geçmişle eğit, gelecekte sına. Karıştırma yapılmaz; yoksa model geleceği görür."""
    cut = int(len(df) * (1 - test_ratio))
    return df.iloc[:cut], df.iloc[cut:]


def evaluate(df, test_ratio=0.2):
    train, test = time_split(df, test_ratio)
    model = make_pipeline(StandardScaler(), LinearRegression())
    model.fit(train[FEATURES], train["target"])
    predicted = model.predict(test[FEATURES])

    actual = test["close"] * (1 + test["target"])
    up_share = float((test["target"] > 0).mean())
    return {
        "test_period": (test.index[0], test.index[-1]),
        "test_days": len(test),
        "mae_model": float(np.abs(actual - test["close"] * (1 + predicted)).mean()),
        # Saf tahmin: "yarın = bugün"
        "mae_naive": float(np.abs(actual - test["close"]).mean()),
        "direction_model": float(((predicted > 0) == (test["target"] > 0)).mean()),
        # Yön için kıyas: testte hep en sık görülen yönü söylemek
        "direction_majority": max(up_share, 1 - up_share),
    }
