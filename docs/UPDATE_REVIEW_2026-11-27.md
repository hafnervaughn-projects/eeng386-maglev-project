# Project update review — November 27, 2026

## What was compared

Reviewed the live 11-slide PowerPoint, its visible speaker note on slide 2, and the opening two pages of the shared Word notes. Compared those with the November 17 meeting summary and November 19 research/model in this repository. Git fetch found no new remote commits beyond `63aa26f`; the changes reviewed are in the shared Office materials, not new repository code.

There is no saved earlier slide deck in this repository, so this is a comparison against our earlier documented project direction, not a complete PowerPoint version-history diff. The live files were not edited. Later Word pages were not reliably accessible in this review, so no claim is made that every Word change was captured.

## The main changes and their meaning

| Earlier direction | Current slides | Context |
|---|---|---|
| Shanghai Transrapid | Slide 2 selects Linimo / Chubu HSST | A different real system now anchors the project. Shanghai-specific papers remain useful modeling references, but should not be presented as Linimo specifications. |
| Lift/stability with possible control simulation | Slides 4–5 specify static analysis, ideal materials, one magnet/rail pair, level train; controller and gap sensor removed from the model | This narrows the project to the current needed for force balance. It does not demonstrate stable, controlled levitation. |
| Generic U-core model we defined for background work | Slide 4 cites patent US 4,289,074; slides 5–6 show patent Figure 2 and a simplified core/rail diagram | The geometry now has an identified inspiration. A patent figure does not establish that the exact assembly is installed on Linimo. Its connection must be stated and sourced separately. |
| Force-versus-gap/current parameter sweep | Slide 7 proposes solving for I(d) | The equilibrium-current curve in our existing MATLAB sweep is directly relevant. It is still based on illustrative inputs until the team sources or explicitly adopts parameters. |
| Broad list of candidate concepts | Slides 3 and 6 emphasize Chapter 5 and Ampère's loop | The scope is becoming magnetostatics plus magnetic force/energy. Name those specific concepts explicitly to meet the rubric's two-concept criterion. |
| Planned presentation | 11-slide outline with model/derivation material and later placeholders | The structure exists, but the visible deck does not yet contain a completed results story. |

## Slide-by-slide explanation

1. **Title:** magnetic levitation trains and author names. The names changed during the live review, so treat credit as actively edited; verify the final team list.
2. **Overview:** introduces wheel/rail contact reduction and selects Linimo. The speaker note explains the choice through separate lift/propulsion functions, closer model geometry, fewer assumptions, and lower-speed context. That is useful material for the required ambiguity section, provided the team describes the actual alternatives and reflects on the decision.
3. **Levitation concepts:** describes coil-generated attraction and links the project to Chapter 5. Explain the current producing a magnetic field, the iron/air magnetic path, and the resulting force. “MagLev” alone is an application label, not a second textbook principle.
4. **Model scope:** identifies the patent and assumptions. State what “ideal” means: for example, whether core permeability is treated as infinite, and whether leakage/fringing and saturation are neglected.
5. **One magnet/rail pair:** removes the controller and gap sensor from the simplified analysis. Clarify that the real system still uses gap regulation. The suspension-unit mass must be the load supported by the modeled magnet, not automatically the mass of the full train.
6. **Derivation setup:** shows a dashed magnetic path through the rail/core and both air gaps. That prepares Ampère's law. Define the gap length, pole cross-sectional area, core path length, and total linked coil turns before writing equations.
7. **Derivation goal:** proposes field → force → required current versus gap. Replace “Newton's 3rd law for force required” with Newton's second law at static equilibrium: net vertical force is zero, hence total magnetic lift equals weight. Third-law force pairs act on different bodies.
8. **Concepts used in derivation:** currently a title and content placeholder. Fill with named laws actually used and where they enter the calculation.
9. **Simulation:** currently a title and content placeholder. Our existing static MATLAB sweep is an available starting point, not evidence that the team's final simulation is complete.
10. **Results, analysis, conclusion:** currently a title and content placeholder. Explain the operating point, parameter sensitivity, and limits of the model.
11. **Sources:** currently a title and content placeholder. Include the operator, patent, relevant research, and image attributions.

## Independent checks and technical context

The [Linimo operator's explanation](https://www.linimo.jp/language/en/about/) confirms attractive electromagnets for lift, a nominal **8 mm** gap maintained using a gap sensor, and a separate linear motor for propulsion. It describes each module as containing four levitation electromagnets and one linear induction motor coil. Therefore the slide note is best phrased as separate **levitation magnets and propulsion motor**, rather than implying the train's propulsion is not electromagnetic. This source also lists a maximum speed of 100 km/h; speed is background context, not an input required by a static force model.

The [patent link](https://patents.google.com/patent/US4289074A/en) was identified from the slide citation, but its full text could not be independently retrieved in this pass. Verify title, inventors, figure provenance, and the relationship to Linimo before claiming the patent describes its actual hardware.

For the exact two-gap ideal geometry already defined in `analysis/LIFT_MODEL.md`:

```text
B = mu0 N I / (2d)
F_total = B² A / mu0
I_equilibrium(d) = (2d/N) sqrt(m g0/(mu0 A))
```

Here A is the area of **one** of two equal force-producing pole faces, d is each gap, and m is the supported unit mass. The force on one face is B²A/(2mu0); sum the faces rather than losing or doubling a factor of two. These equations only transfer to the new drawing once its gap count, area, direction of movement, and winding convention agree. Label the pictured “L” as a length distinct from inductance and define pole width as well as depth w. If finite core reluctance is retained, include it in the magnetic path calculation.

The existing script's 10 mm gap and 100 kg load are illustrative, not newly verified Linimo data. The operator's 8 mm value can inform a nominal gap, but does not validate the assumed mass, area, or turns. Changing one parameter does not turn the whole model into a validated train model.

## What remains to finish

- [ ] Agree that Linimo replaces Shanghai as the real-system example; reconcile the README and earlier notes accordingly.
- [ ] Confirm the patent/model relationship and label a conceptual model honestly if exact hardware provenance is unavailable.
- [ ] Define geometry and a sourced or explicitly illustrative parameter table.
- [ ] Complete the Ampère/force/equilibrium derivation, correcting the Newton-law reference.
- [ ] Fill slides 8–11 with concepts, original numerical results, interpretation, and sources.
- [ ] Add the required ambiguity discussion: why Linimo/static lift was selected over Shanghai/full dynamics, alternatives, justification, and reflection.
- [ ] Explain that static equilibrium is not stability; the controller is excluded from the calculation, not unnecessary in reality.
- [ ] Rehearse within the total presentation/Q&A limit and verify team credits.

The useful progress is a clearer, smaller question: **For a specified load and simplified magnet geometry, what current is needed at a chosen air gap?** The remaining work is completing and explaining that calculation, not rebuilding the whole train.
