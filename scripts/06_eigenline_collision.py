# scripts/06_eigenline_collision.py
import sympy as sp

b = sp.symbols("b", real=True)
M = sp.Matrix([[1, 1], [b, 1]])
print("Eigenvalues as function of b:", M.eigenvals())
for bval in [1, 0, -1]:
    m = M.subs(b, bval)
    print(f"b={bval}: eigenvals={m.eigenvals()}, eigenvects={m.eigenvects()}")
