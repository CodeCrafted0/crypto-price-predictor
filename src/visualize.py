import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402


def plot_price(prices, path):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(prices.index, prices["Close"])
    ax.set(xlabel="Tarih", ylabel="Fiyat (USD)", title="Bitcoin günlük kapanış fiyatı")
    ax.grid(True)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def plot_returns_histogram(prices, path):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(prices["Close"].pct_change().dropna() * 100, bins=50)
    ax.set(xlabel="Günlük getiri (%)", ylabel="Gün sayısı", title="Günlük getiri dağılımı")
    ax.grid(True)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
