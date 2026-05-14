import numpy as np
from typing import Callable
from src.engine.simulation_engine import MonteCarloEngine

def calculate_var(payoffs: np.ndarray, initial_premium: float, confidence_level: float = 0.95) -> float:
    """
    Calculate Value at Risk (VaR) based on the profit/loss distribution.
    P&L = Payoff - Initial Premium
    """
    pnl = payoffs - initial_premium
    sorted_pnl = np.sort(pnl)
    index = int((1 - confidence_level) * len(sorted_pnl))
    return -sorted_pnl[index]

def calculate_cvar(payoffs: np.ndarray, initial_premium: float, confidence_level: float = 0.95) -> float:
    """
    Calculate Conditional Value at Risk (CVaR) / Expected Shortfall.
    """
    pnl = payoffs - initial_premium
    sorted_pnl = np.sort(pnl)
    index = int((1 - confidence_level) * len(sorted_pnl))
    return -np.mean(sorted_pnl[:index])

class GreeksCalculator:
    """
    Calculate Greeks using finite difference methods.
    """
    def __init__(self, engine: MonteCarloEngine):
        self.engine = engine

    def delta(self, payoff_func: Callable, n_paths: int, n_steps: int, T: float, r: float, sigma: float, ds: float = 0.01) -> float:
        """
        Calculate Delta: dV/dS using Common Random Numbers (CRN) to reduce variance.
        """
        s0 = self.engine.process.s0
        
        # Generate random numbers once to use for both prices
        dt = T / n_steps
        z = np.random.standard_normal((n_paths, n_steps))
        dW = np.sqrt(dt) * z
        W = np.cumsum(dW, axis=1)
        W = np.insert(W, 0, 0, axis=1)
        t = np.linspace(0, T, n_steps + 1)

        def get_price(s_init):
            paths = s_init * np.exp((r - 0.5 * sigma**2) * t + sigma * W)
            payoffs = payoff_func(paths)
            return np.exp(-r * T) * np.mean(payoffs)

        p_plus = get_price(s0 + ds)
        p_minus = get_price(s0 - ds)
        
        return (p_plus - p_minus) / (2 * ds)

    def gamma(self, payoff_func: Callable, n_paths: int, n_steps: int, T: float, r: float, sigma: float, ds: float = 0.01) -> float:
        """
        Calculate Gamma: d^2V/dS^2
        """
        s0 = self.engine.process.s0
        
        p_mid = self.engine.price_derivative(payoff_func, n_paths, n_steps, T, r, sigma)
        
        self.engine.process.s0 = s0 + ds
        p_plus = self.engine.price_derivative(payoff_func, n_paths, n_steps, T, r, sigma)
        
        self.engine.process.s0 = s0 - ds
        p_minus = self.engine.price_derivative(payoff_func, n_paths, n_steps, T, r, sigma)
        
        self.engine.process.s0 = s0
        
        return (p_plus - 2 * p_mid + p_minus) / (ds**2)

    def vega(self, payoff_func: Callable, n_paths: int, n_steps: int, T: float, r: float, sigma: float, dsigma: float = 0.01) -> float:
        """
        Calculate Vega: dV/dsigma
        """
        p_plus = self.engine.price_derivative(payoff_func, n_paths, n_steps, T, r, sigma + dsigma)
        p_minus = self.engine.price_derivative(payoff_func, n_paths, n_steps, T, r, sigma - dsigma)
        
        return (p_plus - p_minus) / (2 * dsigma)
