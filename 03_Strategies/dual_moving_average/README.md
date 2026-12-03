# Dual Moving Average Strategy

A foundational quantitative trading strategy implemented in Python.

## Features
- Simulates stock price using Geometric Brownian Motion (GBM).
- Calculates 5-day and 20-day moving averages.
- Generates buy (Golden Cross) and sell (Death Cross) signals using `.shift(1)` to prevent look-ahead bias.
- Visualizes price, MAs, and signals using Matplotlib.

## Preview

![Dual moving average strategy preview](ma_crossover_preview.png)

## How to run

```bash
python ma_crossover.py
```

The script saves the chart as `ma_crossover_preview.png` in this directory and
opens it in a Matplotlib window. Prices are simulated for educational use and
are not historical market data or investment advice.
