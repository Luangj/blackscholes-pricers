import numpy as np
from scipy.stats import norm

def d1(S,K,T,r,sigma):
    d1 = (np.log(S/K)+(r + (sigma**2)/2)*T)/(sigma * np.sqrt(T))
    return d1

def d2(S,K,T,r,sigma):
    return d1(S,K,T,r,sigma) - sigma * np.sqrt(T)

def call_price(S,K,T,r,sigma):
    D1 = d1(S,K,T,r,sigma)
    D2 = d2(S,K,T,r,sigma)
    call = S * norm.cdf(D1) - K*np.exp(-r * T) * norm.cdf(D2)
    return call

def put_price(S,K,T,r,sigma):
    D1 = d1(S,K,T,r,sigma)
    D2 = d2(S,K,T,r,sigma)
    put = K * np.exp(-r * T) * norm.cdf(-D2) - S * norm.cdf(-D1)
    return put

def delta(S,K,T,r,sigma, option_type = 'call'):
    D1 = d1(S,K,T,r,sigma)
    if option_type == 'call':
        return norm.cdf(D1)
    elif option_type == 'put':
        return norm.cdf(D1) - 1
    else:
        raise ValueError("option_type must be 'call' or 'put'")
def gamma(S,K,T,r,sigma):
    D1 = d1(S,K,T,r,sigma)
    return norm.pdf(D1) / (S* sigma * np.sqrt(T))

def vega(S,K,T,r,sigma):
    D1 = d1(S,K,T,r,sigma)
    return S * norm.pdf(D1) * np.sqrt(T)

def theta(S,K,T,r,sigma, option_type = 'call'):
    D1 = d1(S,K,T,r,sigma)
    D2 = d2(S,K,T,r,sigma)
    if option_type == 'call':
        return -1*(S * norm.pdf(D1) * sigma)/(2*np.sqrt(T)) - r*K*np.exp(-r*T)*norm.cdf(D2)
    elif option_type =='put':
        return -1*(S * norm.pdf(D1) * sigma)/(2*np.sqrt(T)) + r*K*np.exp(-r*T)*norm.cdf(-D2)
    else:
        raise ValueError('option_type must be call or put')

def rho(S,K,T,r,sigma, option_type = 'call'):
    D1 = d1(S,K,T,r,sigma)
    D2 = d2(S,K,T,r,sigma)
    if option_type == 'call':
        return K * T * np.exp(-r*T) * norm.cdf(D2)
    elif option_type == 'put':
        return -K * T * np.exp(-r*T) * norm.cdf(-D2)
    else:
        raise ValueError('option_type must be call or put')
    
