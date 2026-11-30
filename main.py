import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

from src.fetch_data import fetch_crypto_data, load_prices
from src.live_price import get_live_btc_price
from src.model import evaluate
from src.preprocess import make_features
from src.visualize import plot_price, plot_returns_histogram

ROOT = Path(__file__).resolve().parent


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Bitcoin fiyat analizi ve tahmin denemesi")
    parser.add_argument("--start", default="2021-01-01")
    parser.add_argument("--end", default=datetime.now(timezone.utc).date().isoformat(), help="bu gün hariç")
    parser.add_argument("--offline", action="store_true", help="daha önce indirilen veriyi kullan")
    args = parser.parse_args()

    csv_path = ROOT / "data" / "BTC-USD.csv"
    if not args.offline:
        live = get_live_btc_price()
        print(f"Canlı BTC/USDT: {live:,.2f}" if live is not None else "Canlı fiyat alınamadı.")
        fetch_crypto_data("BTC-USD", args.start, args.end, csv_path)
    if not csv_path.exists():
        parser.error("Yerel veri yok; önce --offline olmadan çalıştırın.")

    prices = load_prices(csv_path)
    r = evaluate(make_features(prices))
    print(f"Veri: {prices.index[0]:%Y-%m-%d} – {prices.index[-1]:%Y-%m-%d} ({len(prices)} gün)")
    print(f"Test: {r['test_period'][0]:%Y-%m-%d} – {r['test_period'][1]:%Y-%m-%d} ({r['test_days']} gün)")
    print(f"Ortalama hata: model {r['mae_model']:,.2f} USD | yarın = bugün {r['mae_naive']:,.2f} USD")
    print(f"Yön isabeti:   model %{r['direction_model'] * 100:.1f} | en sık yön %{r['direction_majority'] * 100:.1f}")

    charts = ROOT / "charts"
    charts.mkdir(exist_ok=True)
    plot_price(prices, charts / "price_chart.png")
    plot_returns_histogram(prices, charts / "returns_histogram.png")


if __name__ == "__main__":
    main()
