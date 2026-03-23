import matplotlib.pyplot as plt

def plot_stock(df, ticker="Stock"):
    plt.figure()

    plt.plot(df["date"], df["close"], label="Close Price")
    plt.plot(df["date"], df["ma_10"], label="MA 10")
    plt.plot(df["date"], df["ma_50"], label="MA 50")

    plt.title(f"{ticker} Price Trend")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show(block=False)
    plt.pause(2)
    plt.close()