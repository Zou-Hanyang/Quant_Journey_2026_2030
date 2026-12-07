# Dual Moving Average Strategy

## 1. Research Question and Motivation
Can a simple trend-following strategy (5-day MA crossing 20-day MA) capture upward momentum while avoiding whipsaws in a simulated market?

## 2. Data Source & Assumptions
- **Data**: Generated using Geometric Brownian Motion (GBM) with `S0=100`, `r=0.05`, `sigma=0.2` for isolated unit testing.
- **Frequency**: Daily (252 trading days).

## 3. Signal and Position Definitions
- **Signal**: 
  - `1` (Buy): 5-day MA crosses above 20-day MA (Golden Cross).
  - `-1` (Sell): 5-day MA crosses below 20-day MA (Death Cross).

## 4. Execution Timing & Protection
- Strictly uses `df['Signal'].shift(1)` to ensure orders are executed on the *next* day, eliminating look-ahead bias.

## 5. Performance & Limitations
- **Result**: Successfully identifies major trend shifts (see `result_plot.png`).
- **Limitation**: This basic version does not include transaction costs or slippage. 
- **Next Step**: Integrate real market data (e.g., AKShare) and calculate Sharpe Ratio / Max Drawdown.

![Result Plot](result_plot.png)