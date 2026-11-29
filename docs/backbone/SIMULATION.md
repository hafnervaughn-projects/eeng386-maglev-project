# Original time-domain EMS simulation

This adds original numerical work beyond the earlier static sweep. It is an **ideal teaching model with illustrative feedback**, not a simulation of the production Linimo controller. No slides were changed to include it.

## Question and setup

Can static force balance maintain levitation after a small gap disturbance? Compare fixed current with feedback using the same initial condition and force model.

Let `x=d/d₀`, `u=I/I₀` and `τ=t√(g₀/d₀)`. The reference satisfies `F₀=mg₀`. Since `F/F₀=u²/x²`, downward-positive motion becomes:

`x″=1−u²/x²`, where primes indicate derivatives with respect toτ.

The initial condition is `x(0)=1.025`, `x′(0)=0`: a2.5% opening, mapped to8.2mm for the8mm historical reference. Fixed current uses `u=1`. Illustrative feedback uses:

`u=clip[1+2(x−1)+2x′, 0, 1.5]`.

The gain values and current-ratio clamp are selected for this demonstration, not obtained from Linimo. The actuator supplies the commanded current instantly. There is no coil resistance, voltage limit, time delay, sensor noise, guideway motion, lateral coupling or flexible vehicle. Mass is a lumped reference equivalent. Stop the numerical trajectory when `x` leaves0.5–1.5; the12mm upper cutoff is a model-domain choice, not a collision or train failure threshold.

## Results and interpretation

![Ideal time response](../../figures/backbone/ideal_feedback_response.png)

At fixed current, the gap opens away from equilibrium and reaches the chosen12mm cutoff at approximately79.49ms on the reference time mapping. Illustrative feedback instead approaches the reference, reaching approximately8.023mm at114.23ms; commanded current starts at1.05times reference and decreases toward nominal. This establishes behavior of the stated model only. It does not establish actual settling time, safety or stability margin of a real train.

The current-ratio clamp is inactive for this run: the computed range is approximately1.0024–1.05. It does not demonstrate robustness to current saturation. A real voltage-driven actuator could behave differently even for these modest commands.

## Comparison with theory

Linearize around `x=u=1` with `z=x−1`. Then `z″=2z−2δu`.

- Fixed current: `z″=2z`; with initial rest, `z=εcosh(√2τ)`. This has a growing mode.
- Unclipped illustrative feedback: `δu=2z+2z′`, so `z″+4z′+2z=0`, whose roots are `−2±√2`, both negative.

For the independent small-perturbation comparison use `ε=10⁻⁵` over `0≤τ≤2`. The nonlinear response agrees with the analytical linearization to maximum errors normalized by the analytical curve's maximum of about0.00463% for fixed current and0.0000553% for feedback. A tiny perturbation is used for this theory comparison; the main demonstration uses2.5%.

![Nonlinear numerical result compared with analytical linearization](../../figures/backbone/linear_theory_comparison.png)

## Numerical verification

`analysis/backbone/ems_dynamics.py` uses SciPy's adaptive RK45 with tight tolerances. An independently coded fixed-step RK4 calculation checks the feedback solution at step sizes0.1,0.05,0.025 inτ. Maximum state errors decrease from about9.11×10⁻⁷ to4.95×10⁻⁸ to2.88×10⁻⁹; refinement ratios18.4 and17.2 are consistent with fourth-order convergence.

The script also checks exact equilibrium, perturbation direction and open-loop mechanical-energy conservation in the effective potential `V(x)=−x−1/x`. The energy drift was about3.11×10⁻¹⁵ in normalized units. This effective potential incorporates the ideal fixed-current source interaction; it is not merely the magnetic field energy. These checks verify implementation and agreement with the model's theory, not the correctness of the model for production hardware.

The committed/generated receipt is `figures/backbone/validation.json`; configuration and CSV are stored beside it. Exact current and time mappings use the historical reference, while the normalized equation makes the assumed mechanics explicit.

A base-MATLAB implementation, `matlab/ems_feedback_demo.m`, was also run in MATLAB R2026a. Its `ode45` feedback trajectory matches the Python output to a maximum gap difference of about1.08×10⁻¹³mm on the common sample grid. This checks cross-language implementation agreement, not physical accuracy. MATLAB outputs and a separate receipt are in the same figure directory.

## How to use it for the rubric

The instructor asks for original simulation/experiment, described setup, labeled plots, interpretation and comparison with theory for full bonus consideration. This package provides those components for an original simulation. The instructor decides whether it earns credit, and the team must understand and actually present the result; having code in a repository alone does not meet a presentation criterion.

Suggested45–60second explanation, replacing part of the existing feedback section:

“We simulated the ideal vertical motion after opening the gap by2.5%. At fixed current, lift falls and the gap continues to grow. With our illustrative ideal-current feedback, the model returns toward its equilibrium. We checked the small-disturbance result against an analytical linearization and confirmed numerical convergence. This demonstrates why attraction needs feedback; these are not measured Linimo response times.”

Keep the theory-comparison plot as backup if the talk becomes crowded. Preserve the overall target of about11minutes speaking plus3minutes Q&A.

## Reproduce

```powershell
python analysis/backbone/ems_dynamics.py
```

Requires NumPy, SciPy and Matplotlib. It exports two PNGs, a trajectory CSV, full configuration and verification receipt. See `requirements.txt` in the same analysis folder for the versions used. Force-model source: FTA-MD-26-7029-2002.1, §5.3.2; normalized dynamics/controller and numerical checks are original project calculations.

MATLAB alternative: first keep the supplied `figures/backbone/time_response.csv` as the comparison reference, then run `ems_feedback_demo` from `matlab/`. It requires base MATLAB only and writes its own plot, trajectory CSV and cross-check receipt.
