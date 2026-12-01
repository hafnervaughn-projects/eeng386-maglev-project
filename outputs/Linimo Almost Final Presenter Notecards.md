# Linimo presenter notecards

Based on **Linimo - Almost Final Presentation.pptx**. Use these as speaking cues. Slide numbers refer to that copy. The instructor grades the presentation and Q&A, so these cards cover the criteria without guaranteeing a score.

The cards budget **11:00 through slide 18**, including short clips. Add 25 seconds for handoffs and 3 minutes for questions, for **14:25 total**. Rehearse with actual clips. If a clip is unavailable, skip its placeholder and use the adjacent slide.

### 1 · Magnetic Levitation Trains · 20 sec
- How can a train use magnets that attract the rail and still maintain an air gap?
- We’ll explain Linimo’s lift using electromagnetics and compare our model with a finite-element result.

### 2 · Linimo arrives · 25 sec
- Start the short Blender opening clip.
- “Watch where the vehicle sits relative to the guideway. That gap is what our model explains.”

### 3 · Linimo suspension · 35 sec
- Point to the train and guideway. Magnets underneath the steel rail pull the vehicle **upward**.
- Linimo regulates the gap at about **8 mm**. A separate linear induction motor provides forward thrust.

### 4 · Lift, guidance and propulsion · 35 sec
- **Lift** supports the weight. **Guidance** helps bring a laterally displaced vehicle back toward alignment.
- **Propulsion** is thrust along the track. The vertical model calculates lift only.

### 5 · Electromagnetic lift · 35 sec
- Point to the tightly wound solenoid in textbook Fig. 5‑26(b). Current through the turns creates the field.
- Point to the train schematic. The steel guides the flux around the magnetic circuit and across both gaps.
- This is the first Chapter 5 connection: coil current creates the lifting field.

### 6 · Single-magnet model · 35 sec
- We model one magnet and rail pair under a level, static load.
- Start with equal gaps and a uniform gap field. The analytical model simplifies fringing and saturation.
- The patent drawing illustrates geometry. Production dimensions and winding details remained open.

### 7 · Two-gap magnetic circuit · 40 sec
- Trace the loop through the lower magnet, one gap, the steel rail and the other gap.
- Define **d** as each physical gap and **A** as the area of one pole face.
- Two gaps contribute to the field calculation. Both pole faces contribute to the total attraction.

### 8 · Inside the guideway · 40 sec
- Play the technical Blender segment. Point out the guideway, lift magnet and propulsion motor.
- Narrate lift-off and set-down if shown. Use the clip to explain the arrangement before the equations.

### 9 · Finite-element field and force detail · 25 sec
- Point to the flux lines crossing both gaps. The color scale is magnetic flux density **B in tesla**. This example is at **8 mm and 26.1 A**.
- The other plot divides simulated force by ideal force at the same current. The ratio grows with gap in this run. It is a comparison of the models.

### 10 · Ampère’s law and gap flux · 55 sec
- Follow the dashed magnetic path. Ampère’s law sets the sum of the field drops around it equal to **NI**, the linked ampere-turns.
- The model combines the physical gap and iron reluctance into an effective gap **dₑ**. This gives **B = μ₀NI/(2dₑ)** under the assumed geometry.
- Connect the equation to the field map on slide 9. At fixed current, a larger gap produces a weaker field.

### 11 · Magnetic force and equilibrium · 55 sec
- Second Chapter 5 connection: magnetic energy relates the gap field to **attractive force toward the rail**.
- The pressure is **B²/(2μ₀)** on each face. Two areas **A** give total lift **F = B²A/μ₀**.
- Point to the Linimo schematic. At static equilibrium acceleration is zero, so **F = mg** by Newton’s second law.

### 12 · Field and force relationships / modeling ambiguity · 55 sec
- One sentence: “Ampère’s law takes us from current to field, and magnetic energy takes us from field to force.”
- **Ambiguity:** We needed magnet geometry and linked turns for the calculation, but the production Linimo details were unavailable.
- **Alternatives and choice:** We could model the production magnet if we had those inputs, or use a defined reference geometry. We chose the reference so the theory and simulation could use consistent inputs.
- **Reflection:** That choice let us explain how lift and required current change with gap. The exact production current remains unknown. Confirm this describes what the team actually did.

### 13 · Other EENG 386 connections · 20 sec
- Faraday’s law explains induced currents in the separate linear induction motor and in eddy-current sensing.
- Keep this brief. The two fully applied concepts are the field and force calculations on slides 10–11.

### 14 · Air-gap stability and feedback · 40 sec
- Open the gap slightly at fixed current: lift drops, so gravity opens the gap further.
- The gap sensor measures the displacement. The driver adjusts current to change the lift and restore the gap.
- An equilibrium calculation gives the balance point. This feedback explanation addresses response to a disturbance.

### 15 · Finite-element comparison · 90 sec
- **Setup:** one magnet and rail model. The left plot uses **300 turns** and a **1,000 kg** reference load. The right plot holds current at **26.1 A**. Confirm the geometry, material assumptions and exact comparison equation with the simulation owner before rehearsal.
- **Axes:** both horizontal axes show gap in **mm**. Left vertical axis is required current in **A**, right vertical axis is force in **kN**. Identify the simulation and analytical lines.
- **Results:** at the same load, more gap requires more current. At the same current, more gap means less force. Point to one readable gap and compare the two curves. Agree on that point and confirm the values from the plots before presenting.
- **Reasonableness check:** 1,000 kg corresponds to about **9.81 kN** of weight. Point to the weight line and describe where the force curve crosses it. The directions of both trends agree with the gap-field model.

### 16 · Departure and credits · 25 sec
- Play the short outro once ready. Acknowledge team contributions shown in the credits.
- Advance to the summary for the closing takeaway.

### 17 · How Linimo maintains lift · 20 sec
- **Field:** coil current drives flux through the two air gaps.
- **Force:** the field produces attraction. At static equilibrium, lift equals weight.
- **Feedback:** at fixed current, lift drops as the gap opens. The controller adjusts current to maintain the gap. Invite questions after acknowledging the sources.

### 18 · Sources · 10 sec
- Acknowledge the Linimo operator, textbook, and engineering references. Leave the slide available for questions.
- Before submitting, reconcile the patent citation and add the specific textbook figure and operator image credits.

## Hidden slides for Q&A

- **19 · Team derivation, field and flux:** trace the Ampère contour and define field intensity, flux density and magnetic flux.
- **20 · Equations and definitions:** clarify why there are two gaps in the field equation and two pole faces in the force equation.
- **21 · HSST reference results:** explain that the historical operating point is a separate calculation. The estimated 28 A depends on the ideal model and historical inputs.
- **22 · Team derivation, inductance and force:** explain flux linkage, inductance and fixed-current coenergy if asked how the force expression follows.

## Before class

- Replace the three Blender placeholders or skip them in show mode. Confirm credits and speaking handoffs.
- Have the simulation owner verify the settings and the specific curve comparison the team will say aloud.
- Rehearse with the real clips and stop the formal talk around 11 minutes. Reserve roughly 3 minutes for questions.
- Send the slides to the instructor before class, and follow the course’s Canvas submission instructions.
