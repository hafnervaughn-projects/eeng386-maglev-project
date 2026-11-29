# Team decisions and independent review

Use this to convert prepared background into the team's own understanding and contribution evidence. Owners below are intentionally unassigned; no participation or agreement is invented.

## Decision record to complete together

**Ambiguity A — Which data can support a quantitative claim?**

- Option1: a production-Linimo magnet model, requiring production winding, pole geometry and load data not yet established.
- Option2: a coherent historical HSST-100 reference calculation, with its connection to Linimo and limits stated.
- Proposed choice: option2 for traceability and available time; do not claim identical production hardware.
- Reflection prompt: Did this tradeoff preserve a useful device explanation? Which claims remain impossible?
- Team-confirmed wording / date / participants: **pending**.

**Ambiguity B — How much dynamics belongs in the presentation?**

- Option1: static analysis only; simpler and easier to defend, but it cannot demonstrate time response.
- Option2: add the original ideal nonlinear simulation, making the instantaneous-current assumption explicit.
- Option3: a full voltage-driven field/controller model; higher fidelity but requires unavailable parameters and validation.
- Proposed choice: retain the static calculation and use option2 only as a brief replacement for part of the feedback explanation; leave option3 as further work.
- Reflection prompt: Did the added simulation clarify feedback without distracting from EM concepts or exceeding time?
- Actual team choice / rationale / reflection: **pending**.

## Meaningful work to split

| Work area | Concrete deliverable | Owner / reviewer |
|---|---|---|
| Primary-source verification | Check S3 Table1 and S4 equations against originals; sign off conventions | Unassigned |
| Magnetostatics explanation | Explain Ampère→B without reading notes; label both gaps and faces | Unassigned |
| Energy/force check | Re-derive force and verify coordinate sign and units | Unassigned |
| Simulation verification | Run scripts; explain assumptions, theory comparison and convergence | Unassigned |
| Production architecture | Verify lift/propulsion/sensor distinctions; prepare safety answer | Unassigned |
| Ambiguity and reflection | Capture actual team decisions using the prompts above | Unassigned |
| Presentation integration | Select minimal evidence, check legibility and update notes if needed | Unassigned |
| Rehearsal and Q&A | Record real timing, handoff issues and unresolved questions | Unassigned |

Names, contributions and reviewer sign-offs should be recorded by the team after the work is done, not assigned retroactively.

## Independent verification checklist

- [ ] The source table describes HSST-100; nobody calls it a production Linimo magnet table.
- [ ] N and A conventions match the actual circuit interpretation; uncertainty is stated.
- [ ] The625kg attraction entry is converted to force and distinguished from65kg magnet weight.
- [ ] Both pressure and coenergy give the same force and use the correct sign.
- [ ] Every graph identifies axes, units, fixed inputs and varying inputs.
- [ ] The ideal-current controller is labeled illustrative; cutoff is not a physical failure limit.
- [ ] Simulated curves are distinguished from analytical comparisons and measured data.
- [ ] Proposed ambiguity wording reflects the team's actual decisions.
- [ ] A timed rehearsal leaves Q&A inside the under15minute limit.

## Questions for instructor discussion if clarification is needed

Draft only; nothing has been sent:

“Our application is Linimo. We use a published HSST-100 magnet as a related reference because exact production winding parameters are not established. Our original nonlinear simulation compares fixed current and illustrative ideal-current feedback, with an analytical small-disturbance comparison and numerical convergence checks. Is that scope appropriate for the original-simulation criterion if we explain its assumptions and limits?”

The project should still be understandable and technically sound without relying on a bonus award.
