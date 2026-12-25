# scripts/02_fourier_gibbs_overshoot.py
import sympy as sp

x, k = sp.symbols("x k", real=True, positive=True)
# Odd square wave of amplitude 1 on (0, pi): S_N(x) = (4/pi) * sum_{m=0}^{M-1} sin((2m+1)x)/(2m+1)
def partial_sum_peak(N_odd_terms: int) -> float:
    x_peak = sp.pi / (2 * N_odd_terms)
    s = (4 / sp.pi) * sum(sp.sin((2 * m + 1) * x_peak) / (2 * m + 1) for m in range(N_odd_terms))
    return float(sp.N(((s - 1) / 2) * 100, 7))  # overshoot % of full jump height 2

gibbs_limit = float(sp.N((sp.Si(sp.pi) / sp.pi - sp.Rational(1, 2)) * 100, 7))
print(f"Exact Wilbraham-Gibbs limit overshoot: {gibbs_limit:.5f}%")
for n in [5, 13, 25]:
    print(f"N={n} odd harmonics peak overshoot: {partial_sum_peak(n):.5f}%")
