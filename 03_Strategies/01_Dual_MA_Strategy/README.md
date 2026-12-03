# Dual Moving Average Strategy

A foundational quantitative trading strategy implemented in Python.

## Features
- Simulates stock price using Geometric Brownian Motion (GBM).
- Calculates 5-day and 20-day moving averages.
- **Signal Generation**: Generates buy (Golden Cross) and sell (Death Cross) signals.
- **Look-ahead Bias Prevention**: Strictly uses `.shift(1)` to ensure trading decisions are only based on previous days' data.
- Visualizes price, MAs, and signals using Matplotlib.

## Project Structure
- `ma_crossover.py`: Main script containing data simulation, strategy logic, and plotting.
- `ma_crossover_preview.png`: Generated chart showing the strategy's performance.

## Preview

![Dual moving average strategy preview](ma_crossover_preview.png)

## How to run

1. Install required dependencies:
```bash
pip install pandas numpy matplotlib
