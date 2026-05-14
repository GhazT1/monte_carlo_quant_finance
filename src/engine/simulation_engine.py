import numpy as np
from typing import Callable, Optional
from src.models.stochastic_process import StochasticProcess

class MonteCarloEngine:
    """
    Core engine for running Monte Carlo simulations.
    """
    def __init__(self, process: StochasticProcess):
        """
        Initialize the engine with a stochastic process.

        Args:
            process (StochasticProcess): The stochastic process to simulate.
        """
        self.process = process

    def run_simulation(self, n_paths: int, n_steps: int, T: float, r: float, sigma: float, **kwargs) -> np.ndarray:
        """
        Run the simulation and return the generated paths.

        Args:
            n_paths (int): Number of simulation paths.
            n_steps (int): Number of time steps.
            T (float): Time to maturity.
            r (float): Risk-free rate.
            sigma (float): Volatility.
            **kwargs: Additional parameters for the process.

        Returns:
            np.ndarray: Simulated paths.
        """
        return self.process.generate_paths(n_paths, n_steps, T, r, sigma, **kwargs)

    def price_derivative(self, payoff_func: Callable[[np.ndarray], np.ndarray], 
                         n_paths: int, n_steps: int, T: float, r: float, sigma: float, 
                         control_variate: Optional[dict] = None,
                         **kwargs) -> float:
        """
        Price a derivative using Monte Carlo simulation with optional variance reduction.

        Args:
            payoff_func (Callable): A function that takes paths and returns payoffs.
            n_paths (int): Number of simulation paths.
            n_steps (int): Number of time steps.
            T (float): Time to maturity.
            r (float): Risk-free rate.
            sigma (float): Volatility.
            control_variate (dict, optional): Dictionary containing 'payoff_func' and 'analytical_price' 
                                             for the control variate.
            **kwargs: Additional parameters.

        Returns:
            float: The estimated price of the derivative.
        """
        paths = self.run_simulation(n_paths, n_steps, T, r, sigma, **kwargs)
        payoffs = payoff_func(paths)
        
        if control_variate:
            # Control Variate Technique
            # Price = Mean(Payoff_target - beta * (Payoff_control - E[Payoff_control]))
            cv_payoffs = control_variate['payoff_func'](paths)
            cv_analytical = control_variate['analytical_price']
            
            # Estimate optimal beta
            cov_matrix = np.cov(payoffs, cv_payoffs)
            beta = cov_matrix[0, 1] / cov_matrix[1, 1]
            
            adjusted_payoffs = payoffs - beta * (cv_payoffs - cv_analytical * np.exp(r * T))
            price = np.exp(-r * T) * np.mean(adjusted_payoffs)
        else:
            price = np.exp(-r * T) * np.mean(payoffs)
            
        return price
