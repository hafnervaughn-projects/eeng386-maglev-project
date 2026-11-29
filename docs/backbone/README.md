# Project backbone — start here

Prepared November 28, 2026. This is the current technical support package for **Linimo as the real application, with a clearly labeled historical HSST-100 reference calculation**. Vaughn approved adding this backbone to GitHub. No team slides were edited during this work; earlier presentation/research files remain separate.

## Read in this order

1. [Course connections](CLASS_CONNECTIONS.md): what each equation explains about the train, with short explanations to rehearse.
2. [Parameters and uncertainty](PARAMETERS_AND_UNCERTAINTY.md): sourced inputs versus assumptions and estimates.
3. [System research](SYSTEM_RESEARCH.md): lift, propulsion, sensing, power and safety boundaries.
4. [Original dynamic simulation](SIMULATION.md): setup, theory comparison, checks and limitations.
5. [Rubric evidence and remaining work](RUBRIC_EVIDENCE.md): every scoring category and what the team still needs to demonstrate.
6. [Decision record and review checklist](TEAM_REVIEW.md): actual team decisions/contributions must be filled in by the team.

The detailed bibliography remains in [the research register](../research/linimo-review/RESEARCH.md). New independent theory sources are linked directly in the relevant documents. The downloaded rubric and syllabus in `canvas-source/` were reread for this pass; no live Canvas changes are claimed.

## Reproduce the evidence

From the repository root:

```powershell
python analysis/presentation_review/plot_sensitivity.py
python analysis/backbone/ems_dynamics.py
```

Dependencies: NumPy, SciPy, Matplotlib. The dynamic receipt records the exact versions used. Outputs are in `figures/presentation-review/` and `figures/backbone/`. MATLAB alternatives: run `hsst_reference_sweep` for statics or `ems_feedback_demo` for dynamics in `matlab/`. The latter uses the supplied Python trajectory CSV for an independent cross-check; both versions were run successfully.

Keep the time-domain work optional for the main talk. If used, replace part of the existing qualitative feedback explanation rather than lengthening the presentation. The existing target is about11minutes speaking plus3minutes Q&A, below15minutes total. Additional technical material belongs in notes or backup.

## What is ready and what remains open

Ready: source register; coherent parameter set; field/force derivation; static sensitivity; original ideal nonlinear time simulation; independent numerical/theory comparisons; class-concept explanations; rubric evidence map; questions to rehearse.

Open: exact production magnet winding/geometry, measured force/current, saturation data, hot resistance, real current-actuator dynamics, controller gains/delays, actual team decision reflection, independent teammate verification and a timed rehearsal. These cannot be replaced by confident wording or additional generic websites.
