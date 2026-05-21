import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from IV import implied_vol


TICKER = 'AAPL'
r = 0.05  #risk free rate

ticker = yf.Ticker(TICKER)

S = ticker.history(period = '1d')['Close'].iloc[-1] #last close price

expiries = ticker.options   #expiry date strings tuples

surface_data = []

for expiry in expiries[:8]:   #first 8 expiries
    chain = ticker.option_chain(expiry)
    calls = chain.calls

    T = (pd.to_datetime(expiry) - pd.Timestamp.now()).days / 365.0  #time to expiry in years


    if T <=0:    #skips expired contracts
        continue

    for i, row in calls.iterrows():
        K = row['strike']

        market_price = (row['bid'] + row['ask']) / 2   #calculate the mid price

        if market_price <= 0:   #skips ended contracts
            continue

        iv = implied_vol(market_price , S , K , T , r , option_type='call')   # solve for sigma using BS

        #drops np.nan results and outlier IVs
        if not np.isnan(iv) and 0.01 < iv < 3.0:
            surface_data.append({
                'moneyness': K / S,
                'T': T,
                'IV': iv,
            })

   

df = pd.DataFrame(surface_data)
fig = plt.figure(figsize=(12,8))
ax = fig.add_subplot(111, projection = '3d')
ax.scatter(df['moneyness'], df['T'], df['IV'] , c = df['IV']) 


ax.set_xlabel('Moneyness (K/S)')
ax.set_ylabel('Time to expiry (years)')
ax.set_zlabel('Implied volatility')
ax.set_title(f'{TICKER} implied volatility surface')
plt.show()