import numpy as np
import matplotlib.pyplot as plt
from src.engine.simulation_engine import MonteCarloEngine
from src.models.stochastic_process import GeometricBrownianMotion
from src.pricing.payoffs import european_call_payoff, asian_call_payoff
from src.risk.metrics import calculate_var, calculate_cvar, GreeksCalculator
from src.utils.black_scholes import black_scholes_price

def run_demo():
    # Parameters
    s0 = 100
    k = 105
    T = 1.0
    r = 0.05
    sigma = 0.2
    n_paths = 10000
    n_steps = 252

    # 1. Initialize Engine and Model
    gbm = GeometricBrownianMotion(s0)
    engine = MonteCarloEngine(gbm)

    # 2. Price European Call
    mc_price = engine.price_derivative(
        lambda p: european_call_payoff(p, k),
        n_paths, n_steps, T, r, sigma
    )
    bs_price = black_scholes_price(s0, k, T, r, sigma)
    
    print(f"European Call Price (Monte Carlo): {mc_price:.4f}")
    print(f"European Call Price (Black-Scholes): {bs_price:.4f}")
    print(f"Error: {abs(mc_price - bs_price):.4f}")

    # 3. Price Asian Call
    asian_price = engine.price_derivative(
        lambda p: asian_call_payoff(p, k),
        n_paths, n_steps, T, r, sigma
    )
    print(f"Asian Call Price (Monte Carlo): {asian_price:.4f}")

    # 4. Risk Metrics
    paths = engine.run_simulation(n_paths, n_steps, T, r, sigma)
    payoffs = european_call_payoff(paths, k)
    var_95 = calculate_var(payoffs, mc_price, 0.95)
    cvar_95 = calculate_cvar(payoffs, mc_price, 0.95)
    
    print(f"95% VaR (P&L): {var_95:.4f}")
    print(f"95% CVaR (P&L): {cvar_95:.4f}")

    # 5. Greeks
    greeks = GreeksCalculator(engine)
    delta = greeks.delta(lambda p: european_call_payoff(p, k), n_paths, n_steps, T, r, sigma)
    print(f"Delta: {delta:.4f}")

    # 6. Visualization
    plt.figure(figsize=(10, 6))
    plt.plot(paths[:100].T, lw=1, alpha=0.6)
    plt.title("Monte Carlo Simulated Paths (First 100)")
    plt.xlabel("Steps")
    plt.ylabel("Price")
    plt.grid(True)
    plt.savefig("/home/ubuntu/monte_carlo_quant_finance/reports/figures/simulated_paths.png")
    print("Saved simulated paths plot to reports/figures/simulated_paths.png")

if __name__ == "__main__":
    run_demo()
