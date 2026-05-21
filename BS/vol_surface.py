import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from IV import implied_vol

TICKER= 'AAPL'
r = 0.05


ticker = yf.Ticker(TICKER)
S = ticker.history(period = '1d')['Close'].iloc[-1]
expiries = ticker.options

surface_data = []

for expiry in expiries[:8]:
    chain = ticker.option_chain(expiry)
    calls = chain.calls

    T = (pd.to_datetime(expiry) - pd.Timestamp.now()).days / 365.0

    if T <=0:
        continue


    for i, in row calls.iterrows():
