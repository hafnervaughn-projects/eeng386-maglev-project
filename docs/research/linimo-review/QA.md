# Questions to rehearse

Answers below separate source claims from calculations. Source numbers refer to [RESEARCH.md](RESEARCH.md).

**Why does attraction lift instead of pull the train downward?** The vehicle magnets sit below the steel rail, so attraction toward the rail acts upward. See the conceptual cross-section, not just a side photograph. S1/S5.

**Is this superconducting maglev?** No. The operator identifies normal-conducting suspension magnets. Do not mix Linimo with the superconducting EDS systems discussed elsewhere. S1.

**Why two factors of two?** Two series gaps give `B=μ₀NI/(2d)`; two pole faces give `F=2[B²/(2μ₀)]A`. A means one face.

**Is 28 A an actual Linimo specification?** No. It is reconstructed from historical HSST-100 geometry, rated attraction and the ideal field model. Production winding details are not established. S2/S3/S4.

**Why 625 kg when the magnet weighs 65 kg?** The developer table lists rated attraction and magnet weight separately. Convert the625kg force entry to6.13kN; do not treat it as magnet self-mass. S3.

**Why does a 2 mm change matter?** At fixed current, going from8to10mm changes lift by `(8/10)²=.64`. The required current for the same lift instead rises by25%.

**Does your right-hand graph prove stable operation?** No. It lists equilibrium operating points. A real controller must use sensed motion/gap and dynamic current response to reject disturbances.

**How is the gap sensed?** Shinkawa describes an eddy-current displacement sensor. A high-frequency coil excites currents in the conductive target; the resulting impedance change depends on gap. It is distinct from the DC-like field model used for average lift. S6.

**What if power fails?** The operator describes batteries supporting levitation during stopping, independent module drivers and emergency rollers. Keep the answer to these documented provisions; our calculations do not evaluate failure safety. S1.

**Does the train have zero friction or consume no energy while floating?** No. Coil resistance dissipates power, propulsion must overcome drag, and the system has collection/braking hardware. Noncontact suspension removes ordinary rolling contact at the support interface; it does not imply zero total loss.

**Is 4 kHz the control bandwidth?** No. A developer paper identifies4kHz current chopping. Switching frequency, controller update rate and closed-loop response bandwidth are different quantities. S7.

**How could the analysis improve?** Obtain production winding/geometry definitions, hot resistance and material curves; compare predicted force with measurements or a validated field model; then model actual current dynamics and feedback. Do not add a visually impressive simulation using invented parameters and call it Linimo validation.
