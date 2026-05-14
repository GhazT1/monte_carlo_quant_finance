import numpy as np

def european_call_payoff(paths: np.ndarray, strike: float) -> np.ndarray:
    """
    Calculate the payoff for a European Call option.
    Payoff = max(S_T - K, 0)
    """
    s_t = paths[:, -1]
    return np.maximum(s_t - strike, 0)

def european_put_payoff(paths: np.ndarray, strike: float) -> np.ndarray:
    """
    Calculate the payoff for a European Put option.
    Payoff = max(K - S_T, 0)
    """
    s_t = paths[:, -1]
    return np.maximum(strike - s_t, 0)

def asian_call_payoff(paths: np.ndarray, strike: float) -> np.ndarray:
    """
    Calculate the payoff for an Asian Call option (Arithmetic Average).
    Payoff = max(Average(S) - K, 0)
    """
    avg_s = np.mean(paths[:, 1:], axis=1) # Exclude S0
    return np.maximum(avg_s - strike, 0)

def lookback_call_payoff(paths: np.ndarray, strike: float = None) -> np.ndarray:
    """
    Calculate the payoff for a Lookback Call option (Fixed Strike).
    Payoff = max(max(S) - K, 0)
    If strike is None, it's a Floating Strike Lookback: max(S_T - min(S), 0)
    """
    if strike is not None:
        max_s = np.max(paths, axis=1)
        return np.maximum(max_s - strike, 0)
    else:
        min_s = np.min(paths, axis=1)
        s_t = paths[:, -1]
        return np.maximum(s_t - min_s, 0)
