import numpy as np
from abc import ABC, abstractmethod

class StochasticProcess(ABC):
    """
    Abstract base class for stochastic processes.
    """
    def __init__(self, s0: float):
        """
        Initialize the stochastic process.

        Args:
            s0 (float): Initial asset price.
        """
        self.s0 = s0

    @abstractmethod
    def generate_paths(self, n_paths: int, n_steps: int, T: float, r: float, sigma: float, **kwargs) -> np.ndarray:
        """
        Generate simulated paths for the asset price.

        Args:
            n_paths (int): Number of simulation paths.
            n_steps (int): Number of time steps.
            T (float): Time to maturity (in years).
            r (float): Risk-free interest rate.
            sigma (float): Volatility of the asset.
            **kwargs: Additional model-specific parameters.

        Returns:
            np.ndarray: A 2D array of shape (n_paths, n_steps + 1) containing the simulated paths.
        """
        pass

class GeometricBrownianMotion(StochasticProcess):
    """
    Implementation of Geometric Brownian Motion (GBM).
    """
    def generate_paths(self, n_paths: int, n_steps: int, T: float, r: float, sigma: float, **kwargs) -> np.ndarray:
        """
        Generate paths using the GBM model: dS = r*S*dt + sigma*S*dW.
        Using the exact solution: S(t) = S(0) * exp((r - 0.5 * sigma^2) * t + sigma * W(t)).
        """
        dt = T / n_steps
        
        # Generate random normal increments
        # Use antithetic variates if requested in kwargs
        if kwargs.get('antithetic', False):
            z_half = np.random.standard_normal((n_paths // 2, n_steps))
            z = np.concatenate([z_half, -z_half], axis=0)
            # Handle odd number of paths if necessary
            if n_paths % 2 != 0:
                z = np.concatenate([z, np.random.standard_normal((1, n_steps))], axis=0)
        else:
            z = np.random.standard_normal((n_paths, n_steps))

        # Calculate the cumulative sum of increments to get the Brownian motion paths
        dW = np.sqrt(dt) * z
        W = np.cumsum(dW, axis=1)
        # Insert initial value 0 at the beginning of each path
        W = np.insert(W, 0, 0, axis=1)

        # Calculate time steps
        t = np.linspace(0, T, n_steps + 1)
        
        # Calculate asset price paths
        paths = self.s0 * np.exp((r - 0.5 * sigma**2) * t + sigma * W)
        
        return paths
