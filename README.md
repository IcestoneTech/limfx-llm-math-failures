# LLM Math Failures: Reproducible SymPy Checks for Silent Calculus & Linear Algebra Traps

Small collection of self-contained Python + [SymPy](https://www.sympy.org/) scripts reproducing six parameterized math problems where plain-text chat LLMs routinely write fluent LaTeX while missing a bifurcation, pole crossing, or domain boundary.

Each script verifies the exact symbolic critical points and numerical values locally in seconds. Every row also links to a static, no-login browser slider built with [LimFx](https://limfx.ai/?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_readme_home) so you can drag the free parameter across the failure threshold.

## 6 Verified Failure Modes

| # | Problem & Failure Mode | What Text LLMs Often Print | SymPy-Verified Result | Local Script | No-Login Interactive Slider |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Hyperbola Closest Point (`xy = 1`, `x > 0`, target `A(a, a)`)** | Appeals to symmetry along `y = x` and returns `P(1, 1)` (`d ≈ 2.1213`) for `a = 2.5`. | At `a = 2.0`, `P(1, 1)` flips into a **local maximum**. For `a = 2.5`, true minima split to `(2, 0.5)` and `(0.5, 2)` (`d ≈ 2.0616`). | [`scripts/01_hyperbola_bifurcation.py`](scripts/01_hyperbola_bifurcation.py) | [Open Lab 01](https://limfx.ai/p/l5M3P2RCqBv2illuTjBLew?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_lab01_hyperbola) |
| 2 | **Square-Wave Fourier Series & Gibbs Phenomenon** | Claims uniform convergence as harmonic order `N -> inf` or understates peak overshoot. | Overshoot converges to `(1/pi)*Si(pi) - 1/2 ≈ 8.949%` of the full jump height `2` (`~8.9557%` at `N = 25` odd harmonics, peak `≈ 1.1791`, i.e. `0.1791` above `+1`) and never vanishes at the jump discontinuity. | [`scripts/02_fourier_gibbs_overshoot.py`](scripts/02_fourier_gibbs_overshoot.py) | [Open Lab 02](https://limfx.ai/p/nEzG8aJ7GmaT-eiyplTq4A?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_lab02_fourier) |
| 3 | **Pipe Around a Hallway Corner (`a = 8`, `b = 1`)** | Maximizes `L(theta)` instead of minimizing the wall-to-wall bottleneck, or drops `theta in (0, pi/2)` check. | Max passable pipe equals `min L(theta) = (a^(2/3) + b^(2/3))^(3/2) = 5^(3/2) ≈ 11.1803 ft` at `tan(theta) = 2`. | [`scripts/03_corner_pipe_bottleneck.py`](scripts/03_corner_pipe_bottleneck.py) | [Open Lab 03](https://limfx.ai/p/oRz-8WX34lN0DbZjONAIIw?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_lab03_pipe) |
| 4 | **Polar Limacon `r = 1 + k cos(theta)` Shared Area (`k > 1`)** | Integrates `0` to `2*pi` without splitting at the pole crossing `r = 0`, double-counting the inner loop. | For `k > 1`, `r(theta) = 0` at `theta = arccos(-1/k)` creates an inner loop whose area must be split explicitly. | [`scripts/04_limacon_inner_loop_area.py`](scripts/04_limacon_inner_loop_area.py) | [Open Lab 04](https://limfx.ai/p/XBiOro97-_ENKkPKc7ChsA?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_lab04_limacon) |
| 5 | **Logarithm Taylor Remainder vs. Lagrange Bound (`ln(1 + x^2)`)** | Applies the alternating series bound outside `|x| <= 1` or confuses the 5th-derivative Lagrange bound with the tighter alternating bound. | At `c = 0.8`, actual error `|ln(1.64) - P_4(0.8)| ≈ 0.0595`, alternating bound `c^6 / 3 ≈ 0.0874`; series diverges for `|x| > 1`. | [`scripts/05_log_taylor_lagrange_error.py`](scripts/05_log_taylor_lagrange_error.py) | [Open Lab 05](https://limfx.ai/p/3_WN_W4aJZRqE15c69A6Vg?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_lab05_taylor) |
| 6 | **2x2 Matrix Eigenline Collision (Shear to Complex Rotation)** | Assumes two distinct real eigenvectors exist across the parameter sweep or drops the defective Jordan case. | Varying `b` in `[[1, 1], [b, 1]]` collapses both real eigenlines onto `[1, 0]^T` at `b = 0` (defective) and flips to complex rotations for `b < 0`. | [`scripts/06_eigenline_collision.py`](scripts/06_eigenline_collision.py) | [Open Lab 06](https://limfx.ai/p/cHA_MMQ1QeBC-D_8z6ErTQ?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_lab06_eigen) |

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
for f in scripts/0*.py; do python3 "$f"; done
```

## Contributing New Counterexamples

Pull requests with clean, self-contained SymPy scripts (standard textbook/exam math archetypes, zero copyrighted test banks) are welcome. Please include:
1. The exact prompt statement and free parameter range.
2. The symbolic check showing where a naive symmetry or boundary assumption breaks.
3. No external data files or paid API keys required to run.

## About & Contact

Maintained independently by the [LimFx](https://limfx.ai/?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_readme_footer) engineering team (IcestoneTech Inc.).
- Browser workspace (100 free credits on signup): https://limfx.ai/dashboard?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_readme_workspace
- Technical write-up on calculus boundary traps: https://limfx.ai/blog/why-chatgpt-and-claude-fail-calculus-boundary-conditions?utm_source=github&utm_medium=oss_intl&utm_campaign=oss_202701_p0&utm_content=gh_readme_blog
- Questions or bug reports: `support@limfx.ai`

## License

MIT License. See `LICENSE` for details.
