# Rubric evidence and gap audit

Checked November28,2026 against the downloaded instructor rubric, `canvas-source/Group Project Presentation Rubric.docx`, and local project requirements. A prepared artifact is not proof that the team can present or defend it. No score is promised.

| Criterion | Prepared evidence | What still requires the team |
|---|---|---|
| Clarity / organization,3 | Existing review deck follows question→system→geometry→theory→results→control→reflection; [class explanations](CLASS_CONNECTIONS.md), glossary below and rehearsal schedule | Explain every figure and unfamiliar term; rehearse transitions; check projector legibility |
| Technical depth / accuracy,4 | Correct two-gap model, area convention, pressure/coenergy cross-check, [parameter ledger](PARAMETERS_AND_UNCERTAINTY.md), [dynamic theory comparison](SIMULATION.md) | Independent teammate check; distinguish measured/published/derived/illustrative quantities; answer questions accurately |
| Course connections,3 | [Two main concepts](CLASS_CONNECTIONS.md): Ampère/magnetic circuits predicts B; magnetic energy predicts F. Faraday/inductance and sensing support Q&A | State explicitly how each concept accounts for device behavior; check textbook subsection labels in the assigned copy |
| Analysis / results,3 | Static source-based field/current calculation; labeled gap sensitivity; pressure/unit check; new nonlinear numerical simulation and error receipt | Interpret what is held fixed; explain assumptions; never label recovery of input force as experimental validation |
| Ambiguity,2 | [Decision template](TEAM_REVIEW.md) sets out production data versus historical reference and analytical versus dynamic scope | Record the team's actual alternatives, reasons and reflection; proposed wording must not become invented meeting history |
| Audience evaluation,5 | Opening question, clean geometry, a64% lift result, control explanation and [Q&A](../research/linimo-review/QA.md) | Deliver clearly and finish on time; audience rating is not under our control |
| Original simulation/experiment,+1 possible | [Dynamic simulation](SIMULATION.md) includes setup, units, interpretation, independent theory comparison and convergence | Team must review/run/explain and present it; instructor decides bonus eligibility. No experimental data are claimed |

## Reasonableness checks to explain

1. Dimensions: `B²/μ₀` has pressure units; multiply by total face area to obtain newtons.
2. Reference field/current reproduce the rated force because it was used as input—consistency, not validation.
3. Doubling current gives four times force; doubling gap gives one quarter force in the ideal model.
4. Historical four-magnet module rating agrees arithmetically with four times the stated single-magnet rating; do not combine that with production vehicle counts to infer capacity.
5. Numerical simulation agrees with its local linearization and an independent integration method; this does not verify omitted actuator/material physics.

## Terms every presenter should know

| Term | Plain-language meaning |
|---|---|
| EMS | Attractive electromagnetic suspension using controlled electromagnets |
| HSST | High Speed Surface Transport development/system family |
| LIM | Linear induction motor, responsible for thrust rather than the static lift calculation |
| Flux Φ / field B | Magnetic flux through an area / flux density in tesla |
| H | Magnetic field intensity, related to B through material response |
| Reluctance ℜ | Opposition to magnetic flux; different from electrical resistance |
| Coenergy | Energy-based quantity convenient for computing force at fixed current |
| Equilibrium | Forces balance at a point |
| Stability | Small disturbances remain bounded or return toward an operating point |
| Gap sensor | Noncontact measurement used by the controller; it is not the lifting magnet |
| Switching frequency / bandwidth | Rate of electronic switching / rate range the whole closed-loop system can track or reject |

## Readiness gates

- **Prepared locally:** source-backed theory, numerical evidence and support documents.
- **Independent check pending:** another member checks original source table, equations and winding interpretation.
- **Presentation integration pending:** decide whether to swap the new simulation into the existing feedback section; do not append unlimited slides.
- **Rehearsal pending:** stopwatch run with actual presenters; maintain less-than15minutes including Q&A.
- **Submission pending:** send slides to instructor before class on presentation day and satisfy the older brief's Canvas delivery instruction. No submission was made.
- **Teammate evaluation pending:** follow the assignment when announced; this is separate from audience iClicker ratings.

Vaughn approved adding the backbone documents, code, figures and packet to GitHub. Existing presentation files remain unchanged.
