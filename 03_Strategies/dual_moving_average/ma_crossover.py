from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(42)
returns = np.random.normal(0.001, 0.02, 250)
prices = 100 * np.exp(np.cumsum(returns))
dates = pd.date_range(start="2023-01-01", periods=250)
df = pd.DataFrame({"Close": prices}, index=dates)
df["MA5"] = df["Close"].rolling(window=5).mean()
df["MA20"] = df["Close"].rolling(window=20).mean()
df["Signal"] = 0
df.loc[
    (df["MA5"] < df["MA20"])
    & (df["MA5"].shift(1) >= df["MA20"].shift(1)),
    "Signal",
] = -1
df.loc[
    (df["MA5"] > df["MA20"])
    & (df["MA5"].shift(1) <= df["MA20"].shift(1)),
    "Signal",
] = 1

plt.figure(figsize=(12, 6))
plt.plot(df.index, df["Close"], label="Close Price", alpha=0.5)
plt.plot(df.index, df["MA5"], label="5-Day MA", color="orange")
plt.plot(df.index, df["MA20"], label="20-Day MA", color="red")

buys = df[df["Signal"] == 1]
sells = df[df["Signal"] == -1]

plt.scatter(
    buys.index,
    buys["Close"],
    marker="^",
    color="green",
    s=100,
    label="Buy (Golden Cross)",
)
plt.scatter(
    sells.index,
    sells["Close"],
    marker="v",
    color="black",
    s=100,
    label="Sell (Death Cross)",
)

plt.title("Dual Moving Average Strategy (Local Simulated Data)")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(
    Path(__file__).with_name("ma_crossover_preview.png"),
    dpi=150,
    bbox_inches="tight",
)
plt.show()
