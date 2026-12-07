from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ==========================================
# 1. Data Simulation (Geometric Brownian Motion)
# ==========================================
# We use local simulated data to isolate and validate the strategy logic 
# without relying on unstable external APIs (e.g., yfinance).
np.random.seed(42)  # Lock seed for reproducibility
# Generate 250 days of random returns (mean=0.1%, std=2% daily)
returns = np.random.normal(0.001, 0.02, 250)
# Calculate price path using GBM: S_t = S_0 * exp(cumsum(returns))
prices = 100 * np.exp(np.cumsum(returns))
dates = pd.date_range(start="2023-01-01", periods=250)
df = pd.DataFrame({"Close": prices}, index=dates)

# ==========================================
# 2. Moving Averages Calculation
# ==========================================
# Calculate 5-day (fast) and 20-day (slow) Simple Moving Averages
df["MA5"] = df["Close"].rolling(window=5).mean()
df["MA20"] = df["Close"].rolling(window=20).mean()

# ==========================================
# 3. Signal Generation (Crossover Logic)
# ==========================================
df["Signal"] = 0

# SELL Signal (Death Cross): 
# Fast MA crosses BELOW slow MA today, but was ABOVE or EQUAL yesterday.
# CRITICAL: .shift(1) is used to strictly prevent Look-Ahead Bias.
# We can only make decisions based on data available up to yesterday.
df.loc[
    (df["MA5"] < df["MA20"])
    & (df["MA5"].shift(1) >= df["MA20"].shift(1)),
    "Signal",
] = -1

# BUY Signal (Golden Cross):
# Fast MA crosses ABOVE slow MA today, but was BELOW or EQUAL yesterday.
df.loc[
    (df["MA5"] > df["MA20"])
    & (df["MA5"].shift(1) <= df["MA20"].shift(1)),
    "Signal",
] = 1

# ==========================================
# 4. Visualization
# ==========================================
plt.figure(figsize=(12, 6))

# Plot price and moving averages
plt.plot(df.index, df["Close"], label="Close Price", alpha=0.5)
plt.plot(df.index, df["MA5"], label="5-Day MA", color="orange")
plt.plot(df.index, df["MA20"], label="20-Day MA", color="red")

# Extract points for buy and sell signals
buys = df[df["Signal"] == 1]
sells = df[df["Signal"] == -1]

# Mark buy signals with green upward triangles
plt.scatter(
    buys.index,
    buys["Close"],
    marker="^",
    color="green",
    s=100,
    label="Buy (Golden Cross)",
)

# Mark sell signals with black downward triangles
plt.scatter(
    sells.index,
    sells["Close"],
    marker="v",
    color="black",
    s=100,
    label="Sell (Death Cross)",
)

# Formatting the chart for professional presentation
plt.title("Dual Moving Average Strategy (Local Simulated Data)")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.grid(True)
plt.tight_layout()  # Adjust layout to prevent clipping

# Save the output plot to the same directory as the script
plt.savefig(
    Path(__file__).with_name("ma_crossover_preview.png"),
    dpi=150,
    bbox_inches="tight",  # Ensure no labels are cut off
)
plt.show()
