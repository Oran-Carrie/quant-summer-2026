"""
Week 1, Day 1: pull AAPL data, compute log returns, plot the distribution.
"""

import numpy as np #import vectorised operations
import pandas as pd #import functions to help process tabular data
import matplotlib.pyplot as plt # functons for creatin the plots
import yfinance as yf #import all relavent financial info

# Pull 5 years of daily AAPL data
ticker = "AAPL" #variable to specify what data we are pulling
data = yf.download(ticker, period="5y", auto_adjust=True) # pull the data we want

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

from scipy.stats import norm

fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(returns, bins=80, density=True, edgecolor="black", alpha=0.6, label="Empirical")

# Overlay a normal distribution with the same mean and std
x = np.linspace(returns.min(), returns.max(), 500)
mu, sigma = returns.mean(), returns.std()
ax.plot(x, norm.pdf(x, mu, sigma), "r-", linewidth=2, label="Normal fit")

ax.set_title(f"{ticker} daily log returns vs normal distribution (5y)")
ax.set_xlabel("Log return")
ax.set_ylabel("Density")
ax.legend()
plt.tight_layout()
plt.savefig("aapl_returns_vs_normal.png", dpi=120)
plt.show()
