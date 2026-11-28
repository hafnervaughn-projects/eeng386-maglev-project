# Slide 7 companion: current needed for lift

Small handoff for the teammate finishing the derivation slide. This explains the existing ideal model; it does not select final train parameters or complete the slide. Check the two-gap geometry against the team's diagram before using it.

## Suggested equation sequence

Assume negligible iron reluctance, equal pole areas, uniform gap field, and two identical gaps. Both gaps close by the same distance when the magnet rises.

**1. Current creates the gap field — Ampère's law**

\[
NI = \oint H\,dl \approx 2d\frac{B}{\mu_0}
\quad\Rightarrow\quad B=\frac{\mu_0 NI}{2d}.
\]

The factor 2 counts the two air gaps crossed by the magnetic path.

**2. Field produces lift — magnetic energy / pressure**

\[
F_{\rm lift}=2\left(\frac{B^2}{2\mu_0}A\right)
=\frac{B^2A}{\mu_0}
=\frac{\mu_0 N^2 I^2 A}{4d^2}.
\]

Here the factor 2 counts the two force-producing pole faces. It is a separate step from counting gaps in Ampère's law. The longer coenergy derivation is in [LIFT_MODEL.md](LIFT_MODEL.md).

**3. Balance lift against weight — Newton's second law**

\[
\sum F_y=ma_y=0,\qquad F_{\rm lift}=mg_0
\quad\Rightarrow\quad
\boxed{I(d)=\frac{2d}{N}\sqrt{\frac{mg_0}{\mu_0 A}}}.
\]

Use **second law at static equilibrium**, rather than third law, for this step. Weight and magnetic lift act on the same modeled body.

## Symbols to match to the diagram

| Symbol | Definition | Unit |
|---|---|---|
| d | Length of each air gap | m |
| A | Area of each pole face, not both added | m² |
| N | Total linked turns for this magnetic circuit | turns |
| I | Coil current | A |
| B | Normal magnetic flux density in each gap | T |
| m | Total mass supported by this modeled unit | kg |
| g0 | Gravitational acceleration | m/s² |
| mu0 | Air permeability approximation | H/m |

If the diagram labels only depth w, another dimension is needed to define A. Do not use a magnetic-path length as the pole width unless the geometry actually defines it that way.

## Suggested spoken explanation — about 40 seconds

“First we use Ampère's law around the magnetic path. With ideal iron, nearly all the magnetizing drop occurs across the two air gaps. This gives the field in terms of current and gap. Next, magnetic pressure gives the attractive force on each pole face, and we add both forces. Finally, because we are studying a stationary supported load, lift must equal weight. Rearranging gives the current needed at each gap. This is an equilibrium condition: it does not show that the train can maintain that gap without feedback.”

## Handoff

The teammate owning this section still needs to confirm the geometry, choose or source parameters, and decide what equations fit on the slide. Other teammates retain the simulation/results, application research, ambiguity discussion, citations, and presentation work. No live slides were changed for this contribution.
