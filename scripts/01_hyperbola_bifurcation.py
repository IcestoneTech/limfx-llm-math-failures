# scripts/01_hyperbola_bifurcation.py
import sympy as sp

x, a = sp.symbols("x a", positive=True, real=True)
D2 = (x - a) ** 2 + (1 / x - a) ** 2
d1 = sp.simplify(sp.diff(D2, x))
d2 = sp.simplify(sp.diff(D2, x, 2))

print("D^2''(1) =", sp.simplify(d2.subs(x, 1)))  # 4*(2 - a): flips negative for a > 2
for aval in [sp.Rational(3, 2), sp.Integer(2), sp.Rational(5, 2)]:
    crits = [r for r in sp.solve(d1.subs(a, aval), x) if r.is_real and r > 0]
    vals = [(r, sp.N(sp.sqrt(D2.subs({a: aval, x: r})), 6)) for r in crits]
    print(f"a={aval}: positive critical points & distances -> {vals}")
