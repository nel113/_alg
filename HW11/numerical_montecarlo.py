"""
Homework: Numerical Calculus & Monte Carlo Integration
AI Usage Disclosure: This code was written with assistance from Gemini (AI).
"""

import math
import random
from itertools import product


# ============================================================
# 1. Single-variable numerical differentiation and integration
# ============================================================
def diff_1d(f, x, h=1e-6):
    """Central difference approximation of f'(x)."""
    return (f(x + h) - f(x - h)) / (2 * h)


def riemann_1d(f, a, b, n=10000):
    """Midpoint Riemann sum for integral of f(x) from a to b."""
    dx = (b - a) / n
    total = 0.0
    for i in range(n):
        x = a + (i + 0.5) * dx
        total += f(x) * dx
    return total


# ============================================================
# 2. Single-variable Monte Carlo integration
# ============================================================
def monte_carlo_1d(f, a, b, samples=100000, seed=42):
    """Monte Carlo estimate of integral of f(x) from a to b."""
    rng = random.Random(seed)
    total = sum(f(rng.uniform(a, b)) for _ in range(samples))
    return (b - a) * (total / samples)


# ============================================================
# 3. n-variable numerical differentiation (gradient) & integration
# ============================================================
def gradient_nd(f, x, h=1e-6):
    """Central difference approximation of the gradient vector at x."""
    grad = []
    for i in range(len(x)):
        x_plus = list(x)
        x_minus = list(x)
        x_plus[i] += h
        x_minus[i] -= h
        grad.append((f(x_plus) - f(x_minus)) / (2 * h))
    return grad


def integral(f, low, high, steps_per_dim=None):
    """
    Task 3 & 5: n-variable midpoint Riemann sum.
    n is determined by len(low) == len(high).
    """
    if len(low) != len(high):
        raise ValueError("low and high must have the same length.")
    n = len(low)

    # Choose a practical grid density so each dimension finishes quickly
    if steps_per_dim is None:
        if n == 1:
            steps_per_dim = 1000
        elif n == 2:
            steps_per_dim = 100
        elif n == 5:
            steps_per_dim = 8  # 8^5 = 32,768 points
        else:
            steps_per_dim = 2  # Even 2^100 points is intractable!

    total_points = steps_per_dim ** n
    if total_points > 5_000_000:
        raise OverflowError(
            f"Riemann grid infeasible for n={n}: "
            f"{steps_per_dim}^{n} ≈ {total_points:.2e} points (curse of dimensionality)."
        )

    dxs = [(h - l) / steps_per_dim for l, h in zip(low, high)]
    cell_vol = math.prod(dxs)
    midpoints = [
        [l + (i + 0.5) * dx for i in range(steps_per_dim)]
        for l, dx in zip(low, dxs)
    ]

    total = 0.0
    for pt in product(*midpoints):
        total += f(pt)
    return total * cell_vol


# ============================================================
# 4 & 6. n-variable Monte Carlo integration (hypervolume)
# ============================================================
def monte_carlo_nd(f, low, high, samples=100000, seed=42):
    """Monte Carlo estimate of n-variable integral over [low, high]."""
    if len(low) != len(high):
        raise ValueError("low and high must have the same length.")
    rng = random.Random(seed)
    vol = math.prod(h - l for l, h in zip(low, high))
    total = 0.0
    for _ in range(samples):
        pt = [rng.uniform(l, h) for l, h in zip(low, high)]
        total += f(pt)
    return vol * (total / samples)


# ============================================================
# Test Functions & Examples
# ============================================================
def sum_of_squares(x):
    """f(x) = x_1^2 + x_2^2 + ... + x_n^2"""
    return sum(xi * xi for xi in x)


def main():
    print("=== 1. 1D Numerical Differentiation & Integration ===")
    f1 = lambda x: x ** 2
    print(f"d/dx (x^2) at x=3   = {diff_1d(f1, 3.0):.6f}  (exact: 6.000000)")
    print(f"∫_0^1 x^2 dx (Riem) = {riemann_1d(f1, 0.0, 1.0):.6f}  (exact: 0.333333)")

    print("\n=== 2. 1D Monte Carlo Integration ===")
    print(f"∫_0^1 x^2 dx (MC)   = {monte_carlo_1d(f1, 0.0, 1.0):.6f}  (exact: 0.333333)")

    print("\n=== 3. nD Numerical Gradient & Hypervolume (Riemann) ===")
    grad = gradient_nd(sum_of_squares, [1.0, 2.0, 3.0])
    print(f"∇(x^2+y^2+z^2) at (1,2,3) = {[round(g, 6) for g in grad]}  (exact: [2.0, 4.0, 6.0])")
    vol_3d = integral(lambda x: 1.0, [0.0, 0.0, 0.0], [2.0, 3.0, 4.0], steps_per_dim=10)
    print(f"Hypervolume [0,2]x[0,3]x[0,4] (Riem) = {vol_3d:.6f}  (exact: 24.000000)")

    print("\n=== 4. nD Monte Carlo Hypervolume ===")
    mc_vol_3d = monte_carlo_nd(lambda x: 1.0, [0.0, 0.0, 0.0], [2.0, 3.0, 4.0])
    print(f"Hypervolume [0,2]x[0,3]x[0,4] (MC)   = {mc_vol_3d:.6f}  (exact: 24.000000)")

    print("\n=== 5. Riemann integral(f, low, high) for f(x) = sum(x_i^2) on [0,1]^n ===")
    for n in [1, 2, 5, 100]:
        low, high = [0.0] * n, [1.0] * n
        exact = n / 3.0
        try:
            est = integral(sum_of_squares, low, high)
            print(f"n={n:3d}: Riemann = {est:.6f}  (exact: {exact:.6f})")
        except OverflowError as e:
            print(f"n={n:3d}: SKIPPED — {e}")

    print("\n=== 6. Monte Carlo for f(x) = sum(x_i^2) on [0,1]^n ===")
    for n in [1, 2, 5, 100]:
        low, high = [0.0] * n, [1.0] * n
        exact = n / 3.0
        est = monte_carlo_nd(sum_of_squares, low, high, samples=100000)
        print(f"n={n:3d}: MC      = {est:.6f}  (exact: {exact:.6f})")


if __name__ == "__main__":
    main()