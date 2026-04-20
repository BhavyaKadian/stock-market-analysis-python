import pandas as pd
import yfinance as yf

data = yf.download("AAPL", start="2020-01-01", end="2024-01-01")
print(data.head())

import matplotlib.pyplot as plt

data['Close'].plot()
plt.title("AAPL Stock Price Over Time")
plt.show()

data2 = yf.download("MSFT", start="2020-01-01", end="2024-01-01")

data['AAPL'] = data['Close']
data['MSFT'] = data2['Close']

data[['AAPL', 'MSFT']].plot()
plt.title("AAPL vs MSFT Stock Prices")
plt.show()

returns = data[['AAPL', 'MSFT']].pct_change()
returns.plot()
plt.title("Daily Returns of AAPL vs MSFT")
plt.show()

data['MA20'] = data['Close'].rolling(window=20).mean()
data['MA50'] = data['Close'].rolling(window=50).mean()

data[['Close', 'MA20', 'MA50']].plot()
plt.title("AAPL Moving Averages")
plt.show()