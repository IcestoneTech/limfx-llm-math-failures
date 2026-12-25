# scripts/04_limacon_inner_loop_area.py
import sympy as sp

theta = sp.symbols("theta", real=True)
k = sp.Rational(3, 2)
r = 1 + k * sp.cos(theta)
theta0 = sp.acos(-1 / k)
# Full naive integral 0..2pi adds inner loop area on top of outer loop area
total_naive = sp.simplify(sp.Rational(1, 2) * sp.integrate(r**2, (theta, 0, 2 * sp.pi)))
inner_loop = sp.simplify(sp.integrate(r**2, (theta, theta0, sp.pi)))
outer_loop = sp.simplify(total_naive - inner_loop)
print(f"k={k}: pole crossing theta0={sp.N(theta0, 5)} rad")
print(f"Naive 0..2pi integral (outer + inner) = {sp.N(total_naive, 6)}")
print(f"Inner loop area = {sp.N(inner_loop, 6)}, Outer enclosed area = {sp.N(outer_loop, 6)}")
