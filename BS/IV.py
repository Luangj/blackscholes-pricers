from scipy.optimize import brentq
from core import call_price, put_price, vega
import numpy as np
""" S = spot price, K = strike price, T = time to maturity, r = risk free interest rate  """
""" BS(sigma) = Market price ; we want to find where f(sigma) = 0"""

def implied_vol(market_price, S, K, T, r, option_type='call'):

    def f(sigma):

        if option_type == 'call':
            return call_price(S, K, T, r, sigma) - market_price
        return put_price(S, K, T, r, sigma) - market_price
    try:
        return brentq(f,0.0001,5.0)
    except ValueError:
        return np.nan

        


""" newton raphson vs brents method doesnt require derivatives and is waht most production code uses, we give it a fucntion f
and a lower and upper bound, brentq(f,0.0001,5.0) it searches between here until it finds where it intersects 0
  newton raphson uses the derivative of a function such that xn+1 = xn - f(xn)/ f'(xn)
  f(sigma) this is the pricing error
  f'(sigma) = vega
  sigma = sigma - f(sigma) / vega
  sigma(n+1 ) = sigma(n) - (BS(sigma n ) - market) / vega 
   tol is how close enough before we stop iterating
   np.nan means not a number
   """ 

def implied_vol_newton(market_price, S, K , T , r , option_type = 'call', tol = 1e-8, max_itr = 100):
    sigma = 0.24
    for i in range(max_itr):
        if option_type == 'call':
            price = call_price(S, K, T, r, sigma)
        else:
            price = put_price(S, K, T, r, sigma)
        v = vega(S, K, T, r, sigma)
        if v < 10e-10:
            return np.nan 
        sigma_new = sigma - (price - market_price) / v
        if abs(sigma_new - sigma) < tol:
            return sigma_new
        sigma = sigma_new
    return sigma


