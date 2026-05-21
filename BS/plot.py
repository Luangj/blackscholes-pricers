""" Option price vs stock price
Delta vs stock price
Gamma vs stock price
Vega vs stock price
linspace creastes evenly spaced numbers between 2 endponts
t_range gives us 1 month, 3 months , 6 months and 1 year
""" 

import numpy as np
import matplotlib.pyplot as plt
from core import call_price, put_price, delta , gamma , vega, theta

K = 100
r = 0.05
sigma = 0.2
S_range = np.linspace(50,150,200)
T_range = [1/12, 3/12, 6/12 , 1.0] 
""" option vs stock price""" 

fig,ax = plt.subplots(figsize = (10,6))

for T in T_range:
    call_prices = call_price(S_range, K, T, r, sigma)
    put_prices = put_price(S_range, K, T, r, sigma)
    
    ax.plot(S_range, call_prices, label = f'Call, T = {T:.2f}y')
    ax.plot(S_range, put_prices,  label=f'Put, T={T:.2f}y')

ax.axvline(K, color = 'grey')
ax.set_xlabel('stock prices')
ax.set_ylabel('option price')

ax.set_title('option vs stock price')
ax.legend()

""" delta vs stock price""" 
fig,ax = plt.subplots(figsize = (10,6))

for T in T_range:
    deltas = delta(S_range, K, T, r, sigma)
    
    ax.plot(S_range, deltas, label = f'T = {T:.2f}y')
    

ax.axvline(K, color = 'grey')
ax.set_xlabel('stock prices')
ax.set_ylabel('delta')

ax.set_title('delta vs stock price')
ax.legend()


""" gamma vs stock price""" 
fig,ax = plt.subplots(figsize = (10,6))

for T in T_range:
    gammas = gamma(S_range, K, T, r, sigma)
    
    ax.plot(S_range, gammas, label =f'T = {T:.2f}y')
    

ax.axvline(K, color = 'grey')
ax.set_xlabel('stock prices')
ax.set_ylabel('gamma')

ax.set_title('gamma vs stock price')
ax.legend()

""" vega vs stock price""" 

fig,ax = plt.subplots(figsize = (10,6))

for T in T_range:
    vegas = vega(S_range, K, T, r, sigma)
    
    ax.plot(S_range, vegas, label =f'T = {T:.2f}y')
    

ax.axvline(K, color = 'grey')
ax.set_xlabel('stock prices')
ax.set_ylabel('vega')

ax.set_title('vega vs stock price')
ax.legend()


plt.show()


