import numpy as np
from scipy.stats import norm

def black_scholes_price(s0: float, k: float, t: float, r: float, sigma: float, option_type: str = 'call') -> float:
    """
    Calculate the Black-Scholes price for a European option.
    """
    d1 = (np.log(s0 / k) + (r + 0.5 * sigma**2) * t) / (sigma * np.sqrt(t))
    d2 = d1 - sigma * np.sqrt(t)
    
    if option_type == 'call':
        return s0 * norm.cdf(d1) - k * np.exp(-r * t) * norm.cdf(d2)
    elif option_type == 'put':
        return k * np.exp(-r * t) * norm.cdf(-d2) - s0 * norm.cdf(-d1)
    else:
        raise ValueError("option_type must be 'call' or 'put'")
