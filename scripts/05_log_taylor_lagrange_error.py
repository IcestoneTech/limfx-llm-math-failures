# scripts/05_log_taylor_lagrange_error.py
import sympy as sp

x = sp.symbols("x", real=True)
f = sp.log(1 + x**2)
P4 = sp.series(f, x, 0, 6).removeO()
c = sp.Rational(4, 5)  # c = 0.8
actual_err = sp.N(abs(f.subs(x, c) - P4.subs(x, c)), 6)
alt_bound = sp.N(c**6 / 3, 6)
print(f"P_4(x) = {P4}")
print(f"At c=0.8: actual error = {actual_err}, alternating bound c^6/3 = {alt_bound}")
