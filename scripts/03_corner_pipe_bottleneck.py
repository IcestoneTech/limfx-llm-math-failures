# scripts/03_corner_pipe_bottleneck.py
import sympy as sp

theta = sp.symbols("theta", positive=True, real=True)
a, b = sp.Integer(8), sp.Integer(1)
L = a / sp.sin(theta) + b / sp.cos(theta)
dL = sp.simplify(sp.diff(L, theta))
tan_crit = (a / b) ** sp.Rational(1, 3)
theta_crit = sp.atan(tan_crit)
L_min = sp.simplify(L.subs(theta, theta_crit))
L_dd = sp.N(sp.diff(L, theta, 2).subs(theta, theta_crit), 6)
print(f"tan(theta*) = {tan_crit}, min L = {L_min} ≈ {sp.N(L_min, 6)} ft, L''(theta*) = {L_dd} > 0")
