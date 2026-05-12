"""
Week 1, Day 1: pull AAPL data, compute log returns, plot the distribution.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

# Pull 5 years of daily AAPL data
ticker = "AAPL"
data = yf.download(ticker, period="5y", auto_adjust=True)

print(f"Data shape: {data.shape}")
print(data.head())

# Compute log returns from the Close column
data["log_return"] = np.log(data["Close"] / data["Close"].shift(1))

# Drop the first row (NaN from the shift)
returns = data["log_return"].dropna()

print(f"\nReturn stats:")
print(returns.describe())

# Plot the distribution
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(returns, bins=80, edgecolor="black", alpha=0.75)
ax.set_title(f"{ticker} daily log returns (5y)")
ax.set_xlabel("Log return")
ax.set_ylabel("Frequency")
ax.axvline(returns.mean(), color="red", linestyle="--", label=f"Mean: {returns.mean():.4f}")
plt.legend()
plt.tight_layout()
plt.savefig("aapl_returns_hist.png", dpi=120)
plt.show()
