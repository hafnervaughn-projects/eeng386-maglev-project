# Parameter and uncertainty ledger

Source IDs refer to [the primary-source register](../research/linimo-review/RESEARCH.md). A fact about Linimo's production system is not automatically a magnet-level numerical input.

| Quantity | SI value / definition | Evidence and status |
|---|---|---|
| Production operating gap | approximately0.008m | S1 operator; system fact |
| Production configuration |4 lift magnets/module;10 modules/car | S1; do not multiply by historical ratings to infer capacity |
| Historical each-gap reference d₀ |0.008m | S3 Table1, printedp.30 |
| Pole width × length |0.028m ×0.616m | S3 Table1; interpreted as one face |
| Single-face area A |0.017248m² | Derived product, not independently measured |
| Linked turns N |304 | Published table entry; equivalent-circuit winding interpretation remains conditional |
| Rated attraction |625kg-equivalent →6131.25N | S3; g₀=9.81m/s² is our classroom conversion |
| Magnet weight |65kg | S3; distinct from rated attraction; not added again |
| B₀ and I₀ |0.668359T;27.992817A | Derived ideal reference values, not specifications |
| Electrical resistance / hot resistance |Unknown | No watts or coil voltage inferred |
| Core geometry / B–H curve |Unknown | No saturation-margin claim |
| Real controller / actuator limits |Unknown | Illustrative dynamics only |

Keep the two-pole/two-gap convention fixed. A train's full mass, a module rating and a single-magnet pole area cannot be combined without a load-sharing model. The rated-load equilibrium is an inverse calculation for current; recovering the input load does not validate current experimentally.

## Sensitivities that do not require invented tolerances

For the ideal model, `Ieq=(2d/N)√(mg₀/(μ₀A))` and `Breq=√(μ₀mg₀/A)`.

The first-order relative sensitivity is:

`δI/I≈δd/d−δN/N+½δm/m−½δA/A`.

A1% gap change gives about1% current change; a1% load increase gives about0.5% current increase. An unresolved factor-two turn convention changes the inferred current by a factor-two. This is a model-definition issue, not a small statistical error bar. No measured uncertainty distributions are available, so do not plot invented confidence intervals or claim a precise worst-case production current.

At fixed current, `δF/F≈2δN/N+δA/A+2δI/I−2δd/d`. For the large8→10mm change, use the exact0.64 ratio rather than the small-change linear approximation.

## Finite-core correction, conditional on a simple geometry

Let `ρ=ℜ_core/ℜ_gap`. If area/flux assumptions remain unchanged, `B=B_ideal/(1+ρ)` at fixed current. Therefore `F/F_ideal=1/(1+ρ)²`; required current for the same load rises by `(1+ρ)`.

For an illustrative `ρ=.1`, force would be about0.826 times ideal and required current1.1 times ideal. This is a sensitivity example, not a measured HSST core correction. Obtain actual path length, section area and material curve before selectingρ.

## Evidence needed before making a production claim

1. Identify magnet version, drawing revision and whether dimensions describe the whole pole or one segment.
2. Verify turns per coil, coil count, polarity and series/parallel connections; determine linked ampere-turns.
3. Establish rated-force test conditions and effective magnetic versus mechanical gap.
4. Obtain independent current/force measurements or a validated field solution.
5. Add hot resistance, voltage limits and duty cycle before estimating heating/power.

These missing facts are recorded explicitly; they are not filled with generic maglev values.
