# 📈 Advanced Monte Carlo Simulation Framework

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A professional-grade quantitative finance engine for high-fidelity derivatives pricing and risk management. This framework implements industry-standard variance reduction, stochastic volatility modeling, and stable sensitivity analysis.

---

## 🏗️ System Architecture
The framework is built on a modular, object-oriented architecture designed for production-level extensibility and performance.

![Architecture Diagram](https://private-us-east-1.manuscdn.com/sessionFile/hB7snMIV4bJASoEqQrSem7/sandbox/oxNcO3eDoozmm7oFunGW6F-images_1778852986184_na1fn_L2hvbWUvdWJ1bnR1L21vbnRlX2NhcmxvX3F1YW50X2ZpbmFuY2UvcmVwb3J0cy9maWd1cmVzL2FyY2hpdGVjdHVyZV9kaWFncmFt.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvaEI3c25NSVY0YkpBU29FcVFyU2VtNy9zYW5kYm94L294TmNPM2VEb296bW03b0Z1bkdXNkYtaW1hZ2VzXzE3Nzg4NTI5ODYxODRfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwyMXZiblJsWDJOaGNteHZYM0YxWVc1MFgyWnBibUZ1WTJVdmNtVndiM0owY3k5bWFXZDFjbVZ6TDJGeVkyaHBkR1ZqZEhWeVpWOWthV0ZuY21GdC5wbmciLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3OTg3NjE2MDB9fX1dfQ__&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=boGeH8dGivHDd2whwcXDhzcF042ou98bSOW5qQO~3kHP3~CfVWD2tKBKy7SN4GMZQFGbEYuCmxVy~eaEKxvU1xDfuPh3Qb78ySpcBQz2lsuWEZ5adG9r~lxzRAkWSE9inkjWbo1uGowV9E8XgsBRqZbu7gzof0FbRdxgmGtuLN724PX~Pomvt2dkMrphWm~nS5o6K7sINCwpmEEoaqgrTXsr7jUBWGP4ZQCOzk986HxDd0UVAIcherTWgS5Q3LtRoafy7jyBFJh8cLjkgP7AwXy9DGgMrQkwjcKseCw60TU5v-wWa5wyLOjJHq0c7qGo6dwQg~nO78jbhY4ql87nsg__)

---

## 🚀 Key Features

### 1. Advanced Stochastic Modeling
Beyond simple Geometric Brownian Motion (GBM), this engine implements the **Heston Stochastic Volatility Model** to capture the "volatility smile" and mean-reverting variance observed in real markets.

| Model | Use Case | Mathematical Basis |
| :--- | :--- | :--- |
| **GBM** | Baseline Equity Pricing | $dS_t = r S_t dt + \sigma S_t dW_t$ |
| **Heston** | Stochastic Volatility | $dv_t = \kappa(\theta - v_t)dt + \xi \sqrt{v_t} dW^2_t$ |

### 2. High-Fidelity Path Generation
The engine generates thousands of possible future price paths, providing a full distribution of potential outcomes rather than a single point estimate.

![Simulated Paths](https://private-us-east-1.manuscdn.com/sessionFile/hB7snMIV4bJASoEqQrSem7/sandbox/oxNcO3eDoozmm7oFunGW6F-images_1778852986184_na1fn_L2hvbWUvdWJ1bnR1L21vbnRlX2NhcmxvX3F1YW50X2ZpbmFuY2UvcmVwb3J0cy9maWd1cmVzL3NpbXVsYXRlZF9wYXRocw.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvaEI3c25NSVY0YkpBU29FcVFyU2VtNy9zYW5kYm94L294TmNPM2VEb296bW03b0Z1bkdXNkYtaW1hZ2VzXzE3Nzg4NTI5ODYxODRfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwyMXZiblJsWDJOaGNteHZYM0YxWVc1MFgyWnBibUZ1WTJVdmNtVndiM0owY3k5bWFXZDFjbVZ6TDNOcGJYVnNZWFJsWkY5d1lYUm9jdy5wbmciLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3OTg3NjE2MDB9fX1dfQ__&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=QwNDKhd7-xko2zjL7di7-xWkSVBHCoCCoct60PVQLzW1nNjJYCOy3telo35ZE7LakqI1cO0deqWf8khKixs7uucqYze2b1d9haUinEN0RzzsuS6hs~obn0ZuE~IbxiV23L7FU80zk1STmTJOalq-V0pGRAeCi8-pFVoVGWjoN3qCk26QmDN9GdW1kflZnS7kiDMI~C1CJMiXdflnudTwNp4ROKkN6pzaxg8SQ7JzhWjM4~yjXGy53nXU7B4-1HBASAqX94lIaWTjNan9okHZNcmpMCYEeANtERN61gNreiAx~SAnhWJLrr4VDczDmgj8f7domk2vtYdJwBKdKVI6jw__)

### 3. Production-Grade Risk Metrics
*   **Value at Risk (VaR)**: 95% confidence interval for potential portfolio losses.
*   **Conditional Value at Risk (CVaR)**: Expected Shortfall analysis for tail-risk assessment.
*   **Greeks Engine**: Delta, Gamma, and Vega computed using **Common Random Numbers (CRN)** to isolate sensitivities from stochastic noise.

### 4. Variance Reduction Techniques
To ensure accuracy and speed, the framework integrates:
*   **Antithetic Variates**: Mirrored random paths to reduce sample variance.
*   **Control Variates**: Utilizing analytical benchmarks to "correct" complex simulations.

---

## 📂 Project Structure

```text
├── src/
│   ├── engine/      # Core simulation & pricing orchestration
│   ├── models/      # Stochastic processes (GBM, Heston)
│   ├── pricing/     # Payoff logic for European, Asian, Lookback options
│   ├── risk/        # VaR, CVaR, and Greeks calculation
│   └── utils/       # Analytical benchmarks (Black-Scholes)
├── docs/            # Detailed architecture & design documentation
├── reports/         # Generated visualizations and risk reports
└── run_project.py   # Main entry point for demonstration
```

---

## 🚦 Quick Start

```python
from src.engine.simulation_engine import MonteCarloEngine
from src.models.stochastic_process import GeometricBrownianMotion
from src.pricing.payoffs import asian_call_payoff

# Initialize engine with GBM
engine = MonteCarloEngine(GeometricBrownianMotion(s0=100))

# Price an Asian Call Option
price = engine.price_derivative(
    payoff_func=lambda p: asian_call_payoff(p, strike=105),
    n_paths=10000, n_steps=252, T=1.0, r=0.05, sigma=0.2
)
```

---
*Disclaimer: This project is for educational and portfolio purposes. It demonstrates quantitative modeling techniques and should be validated before use in live trading environments.*
