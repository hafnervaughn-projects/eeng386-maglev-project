# System research synthesis

Use this with the existing [seven-source register](../research/linimo-review/RESEARCH.md). Reviewed against the linked operator and supplier material on November28,2026. This synthesis distinguishes subsystem facts from what our calculation establishes.

## Lift, guidance and propulsion

The [operator's English explanation](https://www.linimo.jp/language/en/about/) supports attraction-based lift, gap regulation and the module count. Its [specification page](https://www.linimo.jp/linimo/2018021414360822.html) identifies normal-conducting U-shaped suspension magnets and linear induction propulsion. This is EMS, not superconducting EDS. The static model answers how a defined magnet's excitation relates to vertical lift. It does not predict lateral guidance forces, propulsion thrust or vehicle ride quality.

The same structure can support both vertical attraction and lateral restoring behavior, but a scalar vertical force equation cannot establish lateral stability. Model unequal gaps, offsets and coupled forces separately if extending the project. The current report deliberately keeps that outside the main derivation.

## Sensing and the control chain

[Shinkawa's application article](https://www.shinkawa.co.jp/times/2023_11column_displacement-sensor-2) identifies eddy-current displacement sensing on Linimo. Treat the chain as gap measurement → control computation → current drive → magnetic force → vehicle motion. A static equilibrium-current curve omits all delays and motion. The new simulation adds motion but still assumes an instantaneous current actuator; an electrical extension requires `v=R_eI+dλ/dt` and real driver limits.

Do not confuse magnet PWM/chopping frequency with closed-loop bandwidth. A system can switch current rapidly while its mechanical response remains much slower. The2005 developer paper in the register is the source for the4kHz chopping detail; it is not a source for current production control gains.

## Power and the gap tradeoff

The [FTA historical model](https://rosap.ntl.bts.gov/view/dot/16051/dot_16051_DS1.pdf?download-document-submit=Download), §5.3.2, supports field/force and resistive-loss scaling. Our original algebra gives `Ieq∝d√m` and, at fixed resistance, `Pcoil∝d²m`. Changing gap8→10mm raises the reference equilibrium current25% and coil-loss ratio56.25%. These ratios say nothing about actual train watts or passenger energy consumption.

Tighter gaps reduce required excitation in the ideal model but increase the importance of geometry, disturbances and control. Wider clearance costs excitation. We cannot claim an optimum8mm design from one model; that would require performance objectives, tolerances and thermal/control constraints.

## What the safety source actually supports

The operator describes independent module driver units, emergency rollers and battery-supported levitation during stopping after a supply interruption. This supports a narrow answer about documented provisions. It is not our safety assessment and does not justify claims such as impossible derailment or immunity to every fault. Historical concerns in the2002 FTA assessment must not be presented as an uncorrected defect in today's Linimo.

## Research choices that improve the presentation

- Prefer operator/supplier evidence for production facts and historical developer tables for explicitly historical inputs.
- Prefer an independently checked derivation over adding unrelated equations.
- Explain one quantitative effect clearly: opening the gap from8to10mm at fixed current leaves64% of lift.
- Use the original dynamic result only to demonstrate the ideal instability/control distinction, with its limitation on-screen or spoken.
- Keep full citations, parameter assumptions and computational details available in notes/backbone documents so the talk remains under15minutes including questions.

The strongest unresolved research task is obtaining magnet-level production data. More generic descriptions of maglev cannot resolve that gap.
