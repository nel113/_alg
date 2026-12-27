# Numerical Calculus & Monte Carlo Integration

## AI Usage Disclosure
This project's code and `README.md` were written with assistance from **Gemini (AI)**.

## Overview
Implements numerical differentiation, Riemann integration, and Monte Carlo integration in Python for both single-variable and *n*-variable functions, including test cases for 1D, 2D, 5D, and 100D.

## Tasks Covered
1. **1D Numerical Differentiation & Integration** (`diff_1d`, `riemann_1d`)
2. **1D Monte Carlo Integration** (`monte_carlo_1d`)
3. **nD Numerical Gradient & Hypervolume** (`gradient_nd`, `integral`)
4. **nD Monte Carlo Hypervolume** (`monte_carlo_nd`)
5. **nD Riemann Sum** (`integral(f, low, high)`) on $f(x) = x_1^2 + \dots + x_n^2$ over $[0,1]^n$ for $n = 1, 2, 5, 100$.
   - The exact analytical value is $n/3$.
   - For $n = 100$, even $2^{100} \approx 1.27 \times 10^{30}$ grid points is computationally infeasible (the **curse of dimensionality**), so the code raises and reports this instead of hanging.
6. **nD Monte Carlo Integration** on the same problem for $n = 1, 2, 5, 100$, which scales easily to 100 dimensions.

## How to Run
```bash
python numerical_montecarlo.py