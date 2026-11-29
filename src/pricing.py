import numpy as np
from scipy.stats import norm


def bs_call_price(s0: float, k: float, r: float, q: float, sigma: float, t: float) -> float:
    """Black-Scholes call price with continuous dividend yield."""
    d1 = (np.log(s0 / k) + (r - q + 0.5 * sigma * sigma) * t) / (sigma * np.sqrt(t))
    d2 = d1 - sigma * np.sqrt(t)
    return s0 * np.exp(-q * t) * norm.cdf(d1) - k * np.exp(-r * t) * norm.cdf(d2)


def control_variate_beta(x: np.ndarray, y: np.ndarray) -> float:
    """Sample OLS slope used as control-variate coefficient."""
    x_centered = x - x.mean()
    y_centered = y - y.mean()
    return float((x_centered * y_centered).sum() / (x_centered * x_centered).sum())

