# Breeden-Litzenberger & SABR Option Pricer

This project implements an advanced option pricing engine in Python that combines the **SABR Model approximation (Hagan et al., 2002)** for the volatility surface with the **Breeden-Litzenberger (1978)** framework to price European derivatives with arbitrary payoffs via static replication.

## How It Works

The model overcomes the constant volatility limitation of Black-Scholes in two steps:
1. **Volatility Smile Generation:** It uses Hagan's asymptotic formula for the SABR model to calculate the dynamic implied volatility for each individual strike ($K$). This provides a realistic and asymptotically safe skew/smile, avoiding the explosion risks typical of polynomial extrapolations.
2. **Numerical Integration (Breeden-Litzenberger):** It calculates the second derivative of the payoff with respect to the strike using finite differences. Then, it integrates the continuous portfolio of Vanilla options (weighted by the second derivative) using `scipy.integrate.trapezoid` over a dense grid of strikes.

## SABR Parameters (Hard-Fixed)

Currently, the SABR model parameters are **statically fixed (hard-coded)** in the final execution block of the script to simulate a typical stressed equity market:
*   $\alpha = 0.20$ (Base volatility)
*   $\beta = 1.0$ (Lognormal model)
*   $\rho = -0.50$ (Negative correlation / Equity Skew)
*   $\gamma = 0.40$ (Vol-of-Vol / Tail convexity)

*To simulate different market scenarios (e.g., interest rates where $\rho > 0$), simply modify these values directly in the `main.py` file.*

## Included Example Payoffs

The code includes four pre-set payoff functions to demonstrate the framework's flexibility on both linear and non-linear instruments:

*   **Payoff (a):** $max(S^2 - 1.2S, 0)$ — *Power Option.*
*   **Payoff (b):** $max(S - 1.5, 0)$ — *Standard Call.* (Ideal for testing the convergence of the numerical integral against the closed-form Black-Scholes formula).
*   **Payoff (c):** $max(1.7 - S, 0) + max(S - 1.4, 0)$ — *Strangle Portfolio.*
*   **Payoff (d):** $max(4 - S^3, 0) + max(S - 2, 0)$ — *Composite exotic cubic payoff.*

## Usage

