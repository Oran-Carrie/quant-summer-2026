import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
import yfinance as yf 

ticker = "AAPL"
data = yf.download(ticker, period = "5y", auto_adjust = True)

data["log_return"] = np.log(data["Close"] / data["Close"].shift(1)) 
returns = data["log_return"].dropna()

rm = returns.rolling(60).mean()
rs = returns.rolling(60).std()

S = (rm/rs) * np.sqrt(252)