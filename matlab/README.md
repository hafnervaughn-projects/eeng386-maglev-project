# MATLAB / Simulink

For the current source-based static reference, run `hsst_reference_sweep`, which exports to `figures/hsst-reference/`. Its304turn/8mm/pole dimensions/rated load come from a historical HSST-100 table, not verified production Linimo magnets. See [the parameter ledger](../docs/backbone/PARAMETERS_AND_UNCERTAINTY.md).

The new original nonlinear dynamics and analytical/numerical comparisons are documented in [SIMULATION.md](../docs/backbone/SIMULATION.md). Run `ems_feedback_demo` in base MATLAB; it checks the supplied Python trajectory CSV and exports its own figure/data/receipt. Python implementation: `analysis/backbone/ems_dynamics.py`. Both implementations were run and cross-checked.

The following describes the older illustrative example:

Run `lift_sweep` in MATLAB from this folder. It uses base MATLAB and exports a labeled PNG and CSV to `figures/lift-sweep/`. It checks pressure/coenergy agreement and expected force scaling before exporting.

This is an original static parameter sweep of the illustrative model in [LIFT_MODEL.md](../analysis/LIFT_MODEL.md), not a dynamic simulation or validated Shanghai model. See [PARAMETERS.md](../analysis/PARAMETERS.md) for missing real parameters and interpretation.
