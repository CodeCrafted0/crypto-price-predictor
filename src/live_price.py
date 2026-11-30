"""Binance'ten anlık BTC/USDT fiyatı."""

import requests


def get_live_btc_price():
    """Fiyat alınamazsa None döner."""
    try:
        r = requests.get(
            "https://api.binance.com/api/v3/ticker/price",
            params={"symbol": "BTCUSDT"},
            timeout=10,
        )
        r.raise_for_status()
        return float(r.json()["price"])
    except (requests.RequestException, KeyError, ValueError):
        return None
