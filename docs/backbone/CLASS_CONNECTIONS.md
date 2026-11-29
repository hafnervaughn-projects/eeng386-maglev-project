# Connections to EENG 386

The supplied Fall2026 syllabus assigns Ulaby & Ravaioli, *Fundamentals of Applied Electromagnetics*, 8th edition. It explicitly includes field laws, inductance, Faraday's law and real-world group analysis. The October schedule lists Chapter5 and Chapter6 coverage. The author companion [module index](https://ulabyweb.eecs.umich.edu/em8e/jsmodules/ulaby_modules.html) identifies Chapter5 as magnetostatics and Chapter6 as time-varying Maxwell equations; module numbers are not textbook section numbers. Exact subsection/page numbers should be checked in the team's assigned copy before citing them. Do not invent them.

Use the first two connections in the main talk. The others support technical questions and optional extensions.

## 1. Ampère's law and magnetic circuits — why gap controls field

For a magnetostatic or suitable magnetoquasistatic approximation, `∮H·dl≈NI`. In the air gaps `H=B/μ₀`. With two equal gaps and negligible core drop:

`2dB/μ₀≈NI`, hence `B≈μ₀NI/(2d)`.

Reluctance `ℜ=ℓ/(μA)` converts the distributed field problem into a magnetic circuit. The two gaps contribute `2d/(μ₀A)` in series. `NI` is magnetomotive force, flux is `Φ`, and `NI=ℜΦ`. This is an analogy to a circuit, not electric current physically flowing across the air gap. Steel's higher permeability reduces its contribution but does not make it exactly zero.

**Device consequence:** increasing the gap weakens B at a fixed current. To retain the same field and load, the current must rise. This explains a design tradeoff, not merely a mathematical law.

**Say aloud:** “Most of the magnetic potential drop is across the air. Twice the gap needs about twice the ampere-turns for the same field.”

Support: [FTA §5.3.2](https://rosap.ntl.bts.gov/view/dot/16051/dot_16051_DS1.pdf?download-document-submit=Download), printed pp.5-4–5-5; [MIT6.007 Lecture11](https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/1b370f1907b6218a026b66b798949100_MIT6_007S11_lec11.pdf), slides12–17 for the magnetic-circuit analogy and reluctance.

## 2. Magnetic energy, inductance and force — how a field supports weight

For the ideal linear circuit, `L_c=N²/ℜ=μ₀N²A/(2d)` and coenergy `W′=½L_cI²`. Let positive d point away from the rail. At fixed current the generalized force in that direction is `∂W′/∂d<0`; the upward magnitude is:

`F=−∂W′/∂d=μ₀N²AI²/(4d²)=B²A/μ₀`.

Independently, magnetic pressure on a face is `p=B²/(2μ₀)`; there are two faces, so `F=2pA`. Both routes must agree. Coenergy and stored energy have the same numerical value for a linear material, but the variable held fixed matters when differentiating. Do not apply a fixed-flux energy derivative as if it were a fixed-current derivative.

**Device consequence:** the rail attracts the electromagnet toward a lower-reluctance configuration. At static balance, Newton's second law gives `F=mg₀`; this gives required excitation. Because `F∝I²/d²`, balance alone is unstable without current regulation.

**Say aloud:** “The field creates pressure on two pole faces. Adding those forces gives enough upward lift to balance weight, but any gap disturbance changes that lift.”

Support: [MIT6.007 Lecture12](https://ocw.mit.edu/courses/6-007-electromagnetic-energy-from-motors-to-lasers-spring-2011/b2a568284a52813210586add8b399da8_MIT6_007S11_lec12.pdf), slides9–16, for stored energy, force and the held-variable distinction. Our two-gap coenergy derivation is original, cross-checked with the FTA equation.

## 3. Flux continuity and material boundaries — why steel guides flux

`∇·B=0` implies continuity of the normal component of B at a material boundary. In the ideal series magnetic path, equal areas and negligible leakage let us use approximately the same flux and B through both gaps. `B=μH` then means H is much larger in air than in a high-permeability core for the same B. Tangential H has a jump only to the extent required by free surface current. Neither B nor H can simply be declared uniform everywhere near a real pole edge.

**Device consequence:** a small amount of air can dominate reluctance, while finite core permeability, fringing and saturation limit the simple answer. The model's normal-field pressure formula should not be applied unchanged to an arbitrary oblique field.

## 4. Faraday's law and inductance — why current cannot be changed freely

Flux linkage is `λ=NΦ=L_c(d)I`. With passive terminal-voltage convention,

`v=R_eI+dλ/dt=R_eI+L_c(d)dI/dt+I(dL_c/dd)ḋ`.

The induced emf opposes the flux change; the terminal voltage supplies the resistive drop and changing linkage. The last term is important when the gap moves. It connects the Chapter6 field law to a circuit model. Electrical resistance `R_e` and magnetic reluctance `ℜ` are different quantities with different units.

**Device consequence:** an actual current driver has finite voltage and response time. The original ideal-current simulation intentionally omits those constraints; its controller must not be called a production Linimo design. The power relation is `vI=R_eI²+dW_field/dt−Fḋ`, with d increasing downward. Upward motion gives positive mechanical output `−Fḋ`.

## 5. Induction and force — propulsion and sensing are additional applications

Linimo's operator identifies vehicle-mounted linear induction motors and a conductive track reaction plate. A traveling magnetic excitation induces reaction currents; electromagnetic interaction produces thrust. `J×B` is the force-density framework, not a replacement for a complete LIM model. A motor's traveling-field speed is set by spatial pole pitch and electrical frequency, not by the free-space speed of light. We have not established its operating frequencies, slip or thrust curve.

Shinkawa identifies eddy-current gap sensing on Linimo: a high-frequency sensor field induces target currents and distance alters coil impedance. This is separate from the approximately static average lift field. The sensor supplies information, not the main lift force. [Operator](https://www.linimo.jp/linimo/2018021414360822.html), [sensor supplier](https://www.shinkawa.co.jp/times/2023_11column_displacement-sensor-2).

## Concepts to leave out unless asked

Do not add transmission-line matching, Smith charts, radiation or superconductivity just to list more course topics. They are not needed for this lift model. Two well-explained, correctly applied concepts are stronger than six unconnected equations.
