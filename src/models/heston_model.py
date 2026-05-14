import numpy as np
from src.models.stochastic_process import StochasticProcess

class HestonModel(StochasticProcess):
    """
    Implementation of the Heston Stochastic Volatility model.
    dS_t = r * S_t * dt + sqrt(V_t) * S_t * dW1_t
    dV_t = kappa * (theta - V_t) * dt + xi * sqrt(V_t) * dW2_t
    dW1_t * dW2_t = rho * dt
    """
    def __init__(self, s0: float, v0: float, kappa: float, theta: float, xi: float, rho: float):
        """
        Initialize the Heston model parameters.

        Args:
            s0 (float): Initial asset price.
            v0 (float): Initial variance.
            kappa (float): Rate of mean reversion of variance.
            theta (float): Long-term mean of variance.
            xi (float): Volatility of volatility.
            rho (float): Correlation between asset price and variance.
        """
        super().__init__(s0)
        self.v0 = v0
        self.kappa = kappa
        self.theta = theta
        self.xi = xi
        self.rho = rho

    def generate_paths(self, n_paths: int, n_steps: int, T: float, r: float, sigma: float = None, **kwargs) -> np.ndarray:
        """
        Generate paths using the Heston model with Euler-Maruyama discretization.
        Note: sigma is ignored as volatility is stochastic in this model.
        """
        dt = T / n_steps
        
        # Initialize arrays for prices and variances
        S = np.zeros((n_paths, n_steps + 1))
        V = np.zeros((n_paths, n_steps + 1))
        S[:, 0] = self.s0
        V[:, 0] = self.v0
        
        # Generate correlated Brownian motions
        # Z1, Z2 are independent standard normals
        Z1 = np.random.standard_normal((n_paths, n_steps))
        Z2 = np.random.standard_normal((n_paths, n_steps))
        
        # W1 = Z1, W2 = rho * Z1 + sqrt(1 - rho^2) * Z2
        W1 = Z1
        W2 = self.rho * Z1 + np.sqrt(1 - self.rho**2) * Z2
        
        for t in range(n_steps):
            # Euler-Maruyama discretization
            # We use max(V, 0) to ensure variance stays non-negative (Full Truncation scheme)
            V_plus = np.maximum(V[:, t], 0)
            
            # Update asset price
            S[:, t+1] = S[:, t] * np.exp((r - 0.5 * V_plus) * dt + np.sqrt(V_plus * dt) * W1[:, t])
            
            # Update variance
            V[:, t+1] = V[:, t] + self.kappa * (self.theta - V_plus) * dt + self.xi * np.sqrt(V_plus * dt) * W2[:, t]
            
        return S
