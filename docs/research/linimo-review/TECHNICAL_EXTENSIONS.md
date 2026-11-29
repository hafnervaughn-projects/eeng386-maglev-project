# Original technical extensions

These are our ideal-model calculations, not measured system results. Source assumptions and input provenance are in [RESEARCH.md](RESEARCH.md), S3/S4. Symbols: `d` is each gap, `A` one face, `N` total linked turns, `g₀=9.81 m/s²`. Use `L_c` for inductance to avoid confusing it with a physical length.

## Independent energy derivation

`ℜ≈2d/(μ₀A)`, so `L_c=N²/ℜ=μ₀N²A/(2d)`.

At fixed current, coenergy is `W′=½L_cI²`. Generalized force in the increasing-gap direction is `∂W′/∂d<0`. The upward attractive-force magnitude is therefore `−∂W′/∂d=μ₀N²AI²/(4d²)`. Both gaps change together with vertical displacement; do not introduce another factor of two after differentiation. This agrees with two faces each experiencing pressure `B²/(2μ₀)`.

## Operating point and consistency checks

`A=.028×.616=.017248 m²`, `F₀=625×9.81=6131.25 N`, `N=304`, `d₀=.008 m` give `B₀=.668359 T`, `I₀=27.992817 A` and `p=177738 Pa`.

`p×2A=6131.25 N` and pressure/coenergy formulations agree. Since force was an input used to solve for current, recovery of that force is a consistency check, not measured validation.

## Gap, load and heating sensitivity

For fixed geometry, `Ieq ∝ d√m`. At fixed resistance, equilibrium coil loss `Pcoil=Ieq²R ∝ d²m`. Ratios avoid inventing a resistance or watts.

| Change from reference | Equilibrium current ratio | Coil-loss ratio at fixed R |
|---|---:|---:|
| Gap 8 → 10 mm, load fixed | 1.25 | 1.5625 |
| Load +20%, gap fixed | √1.2 ≈ 1.0954 | 1.2 |
| Both changes together | 1.25√1.2 ≈ 1.3693 | 1.875 |

These are winding-loss ratios only, not total train energy or actual thermal predictions. Resistance varies with temperature; propulsion, electronics and other losses remain outside the model. The generated CSV covers gaps6–10mm and reference-load fractions0.8,1.0,1.2. Larger gaps improve physical clearance but cost magnet excitation in this approximation; tighter gaps increase tolerance/control demands. Selecting an optimum requires more data.

## Local instability follows from the model

Take downward-positive gap displacement, neglect damping, and hold current fixed. With `F(d)=K I²/d²`, `m d̈=mg₀−F`. Linearize at equilibrium:

`δd̈=(2g₀/d₀)δd−(2g₀/I₀)δI`.

At fixed current (`δI=0`), the positive exponential mode has growth rate `√(2g₀/d₀)≈49.52 s⁻¹`, an ideal e-folding time about20.2ms. This is a local lumped-model result, not a measured Linimo instability timescale or controller requirement. The derivative `∂F/∂d≈−1.533×10⁶ N/m` at the reference point explains the reinforcing perturbation.

A hypothetical instantaneous law `δI=k_pδd+k_dδḋ` would give `δd̈+(2g₀k_d/I₀)δḋ+2g₀(k_p/I₀−1/d₀)δd=0`. Positive `k_d` and `k_p>I₀/d₀≈3499 A/m` stabilize this ideal second-order linearization. **These are not implemented gains or a Linimo controller design.** Coil dynamics, delays, sensor noise, saturation, coupled modes and current limits must be modeled before claiming a real stability margin. This analysis stays out of the timed talk.

## How omitted physics changes the model

With a simple finite core, `ℜ_total≈2d/(μ₀A)+ℓ_c/(μ₀μ_r A_c)` and `Φ=NI/ℜ_total`. Leakage means not all linked flux crosses the useful pole face; fringing changes field distribution and effective area. Saturation makes permeability depend on field, so constant `μ_r` fails. Without a B–H curve and full geometry, the calculated0.668T alone does not establish a saturation margin. A 2D/3D field solve could compare the ideal approximation with a more realistic model, but it needs defensible dimensions/material data and independent checks.

## Reproduction

Run `python analysis/presentation_review/plot_sensitivity.py` with NumPy and Matplotlib. Outputs: the slide graph, sensitivity CSV and `calculation_checks.json`. Assertions check equilibrium, pressure, coenergy and current/gap square-law scaling. The plot is a static numerical evaluation of the analytical model; it is not a time-domain simulation or experiment.
