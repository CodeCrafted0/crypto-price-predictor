import numpy as np
import pandas as pd
import pytest

from src import live_price
from src.fetch_data import load_prices
from src.model import evaluate, time_split
from src.preprocess import FEATURES, make_features


@pytest.fixture
def prices():
    rng = np.random.default_rng(1)
    n = 300
    return pd.DataFrame(
        {"Close": 100 * np.exp(np.cumsum(rng.normal(0, 0.02, n))), "Volume": rng.uniform(1e6, 2e6, n)},
        index=pd.date_range("2024-01-01", periods=n, name="Date"),
    )


def test_ozellikler_gelecegi_gormez(prices):
    gun = prices.index[200]
    degisik = prices.copy()
    degisik.loc[degisik.index > gun, ["Close", "Volume"]] *= 7
    a, b = make_features(prices), make_features(degisik)
    pd.testing.assert_series_equal(a.loc[gun, FEATURES], b.loc[gun, FEATURES])


def test_hedef_ertesi_gunun_getirisi(prices):
    gun = prices.index[100]
    beklenen = prices["Close"].iloc[101] / prices["Close"].iloc[100] - 1
    assert make_features(prices).loc[gun, "target"] == pytest.approx(beklenen)


def test_son_gun_atilir(prices):
    assert make_features(prices).index[-1] == prices.index[-2]


def test_egitim_testten_once(prices):
    train, test = time_split(make_features(prices))
    assert train.index.max() < test.index.min()
    assert len(test) == pytest.approx(0.2 * (len(train) + len(test)), abs=1)


def test_saf_tahmin_hatasi(prices):
    df = make_features(prices)
    _, test = time_split(df)
    assert evaluate(df)["mae_naive"] == pytest.approx((test["close"] * test["target"]).abs().mean())


def test_ogrenilebilir_oruntuyu_bulur():
    """Getiri bir gün +%1, bir gün -%1 ise model yönü tam bilmeli."""
    n = 300
    r = np.where(np.arange(n) % 2 == 0, 0.01, -0.01)
    hacim = np.random.default_rng(2).uniform(1e6, 2e6, n)
    df = pd.DataFrame({"Close": 100 * np.cumprod(1 + r), "Volume": hacim}, index=pd.date_range("2024-01-01", periods=n))
    assert evaluate(make_features(df))["direction_model"] == 1


@pytest.mark.parametrize("satir", ["2024-01-02,,5", "2024-01-02,0,5", "2024-01-01,9,5"])
def test_bozuk_veri_reddedilir(tmp_path, satir):
    p = tmp_path / "v.csv"
    p.write_text("Date,Close,Volume\n2024-01-01,10,5\n" + satir + "\n")
    with pytest.raises(ValueError):
        load_prices(p)


def test_canli_fiyat_alinamazsa_none(monkeypatch):
    def patla(*a, **k):
        raise live_price.requests.ConnectionError

    monkeypatch.setattr(live_price.requests, "get", patla)
    assert live_price.get_live_btc_price() is None
