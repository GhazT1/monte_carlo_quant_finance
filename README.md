# Monte Carlo Simulation for Quantitative Finance

This repository presents a professional-grade Monte Carlo simulation framework designed for quantitative finance applications. It aims to provide a robust and extensible toolkit for pricing financial derivatives, assessing market risk, and analyzing various stochastic processes, closely mimicking a production environment setup by a quantitative analyst.

## Project Structure
The project adheres to a structured layout to ensure maintainability, reproducibility, and clarity. The key directories and their purposes are as follows:

```
monte_carlo_quant_finance/
├── data/                   # Storage for raw, interim, processed, and external data
├── docs/                   # Project documentation, including architecture and design
├── models/                 # Trained models or model summaries (e.g., calibration results)
├── notebooks/              # Jupyter notebooks for exploratory data analysis and visualization
├── reports/                # Generated analysis reports and figures
│   └── figures/            # Plots and images generated from analysis
├── src/                    # Core source code of the simulation framework
│   ├── engine/             # Monte Carlo simulation engine
│   ├── models/             # Implementations of stochastic process models
│   ├── pricing/            # Derivative payoff functions and pricing logic
│   ├── risk/               # Risk metrics (VaR, CVaR) and Greeks calculation
│   └── utils/              # General utility functions (e.g., Black-Scholes formula)
├── tests/                  # Unit and integration tests
├── .gitignore              # Specifies intentionally untracked files to ignore
├── LICENSE                 # Project license
├── README.md               # This README file
└── run_project.py          # Script to run the main demonstration
```

## Features
- **Stochastic Process Models**: Includes Geometric Brownian Motion (GBM) and Heston Stochastic Volatility Model for realistic asset price simulation.
- **Derivative Pricing**: Supports European Call/Put, Asian Call, and Lookback Call options.
- **Risk Metrics**: Calculation of Value at Risk (VaR) and Conditional Value at Risk (CVaR) based on profit and loss distributions.
- **Greeks Calculation**: Delta, Gamma, and Vega computed using finite difference methods with Common Random Numbers (CRN) for variance reduction.
- **Variance Reduction Techniques**: Implements Antithetic Variates for path generation and Control Variates for pricing accuracy.
- **Modular Design**: Object-oriented approach for easy extension and integration of new models or derivatives.
- **Performance**: Leverages NumPy for vectorized operations.
- **Documentation**: Comprehensive docstrings and project architecture documentation.

## Getting Started

### Prerequisites
- Python 3.8+
- `numpy`
- `scipy`
- `matplotlib`

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your_username/monte_carlo_quant_finance.git
   cd monte_carlo_quant_finance
   ```
2. Install the required Python packages:
   ```bash
   pip install numpy scipy matplotlib
   ```

### Running the Demonstration
To run a demonstration of the Monte Carlo simulation, including pricing, risk metrics, and a sample path visualization:

```bash
python run_project.py
```

This will output the calculated prices, risk metrics, Greeks, and save a plot of simulated paths to `reports/figures/simulated_paths.png`.

## Usage Examples

### Pricing a European Call Option
```python
from src.engine.simulation_engine import MonteCarloEngine
from src.models.stochastic_process import GeometricBrownianMotion
from src.pricing.payoffs import european_call_payoff

s0 = 100; k = 105; T = 1.0; r = 0.05; sigma = 0.2
n_paths = 10000; n_steps = 252

gbm = GeometricBrownianMotion(s0)
engine = MonteCarloEngine(gbm)

mc_price = engine.price_derivative(
    lambda p: european_call_payoff(p, k),
    n_paths, n_steps, T, r, sigma
)
print(f"European Call Price: {mc_price:.4f}")
```

### Calculating VaR and CVaR
```python
from src.engine.simulation_engine import MonteCarloEngine
from src.models.stochastic_process import GeometricBrownianMotion
from src.pricing.payoffs import european_call_payoff
from src.risk.metrics import calculate_var, calculate_cvar

s0 = 100; k = 105; T = 1.0; r = 0.05; sigma = 0.2
n_paths = 10000; n_steps = 252

gbm = GeometricBrownianMotion(s0)
engine = MonteCarloEngine(gbm)

paths = engine.run_simulation(n_paths, n_steps, T, r, sigma)
payoffs = european_call_payoff(paths, k)

# Assuming an initial premium (e.g., the MC price itself for P&L calculation)
initial_premium = engine.price_derivative(lambda p: european_call_payoff(p, k), n_paths, n_steps, T, r, sigma)

var_95 = calculate_var(payoffs, initial_premium, 0.95)
cvar_95 = calculate_cvar(payoffs, initial_premium, 0.95)

print(f"95% VaR (P&L): {var_95:.4f}")
print(f"95% CVaR (P&L): {cvar_95:.4f}")
```

## Contributing
Contributions are welcome! Please feel free to fork the repository, open issues, or submit pull requests.

## License
This project is licensed under the MIT License - see the `LICENSE` file for details.

## Contact
For any inquiries, please contact [Your Name/Email/LinkedIn].
