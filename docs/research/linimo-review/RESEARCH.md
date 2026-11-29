# Research and source register

Reviewed November 28, 2026. Links below are primary operator, supplier, developer or government assessment sources. Japanese-language passages were read for the specific statements indicated; translations below are paraphrases. Historical documents describe their own versions and dates.

## S1 — Production system and safety

Aichi Rapid Transit: [English features](https://www.linimo.jp/language/en/about/) and [Japanese specifications/safety](https://www.linimo.jp/linimo/2018021414360822.html).

Linimo uses attractive suspension with an approximately 8 mm regulated gap, normal-conducting U-shaped lift/guidance magnets and linear induction propulsion. The operator lists four lift magnets and one motor coil per module, ten modules per car. Its safety description identifies independent module driver units, emergency rollers and batteries that maintain levitation while the train stops after a power interruption. These are system descriptions, not proof that every conceivable failure is harmless. They do not establish pole dimensions, winding turns or operating coil current.

The operator's listed 1500 V is the train electrical supply; do not divide it by the estimated lift current to infer coil resistance. Operator photo used on the new cover is reproduced on [Shinkawa's article](https://www.shinkawa.co.jp/times/2023_11column_displacement-sensor-2), credited there to Aichi Rapid Transit. It replaces the earlier unattributed team photo. No license or permission to reuse beyond the class presentation is asserted.

## S2 — Why HSST is relevant

Hatakeyama, Kusano, Tuchimine, Hanaoka and Murai, *Electrical Equipment for “Linimo” Vehicle*, Toyo Denki Technical Report 110, September 2004, printed pp.28–29. [Supplier paper](https://dl.ndl.go.jp/view/prepareDownload?contentNo=1&itemId=info:ndljp/pid/3049368).

The supplier identifies HSST-100L as the vehicle basis and describes changes for a three-car electrical system. This supports using HSST as relevant background. It does not establish that production Linimo retained every historical HSST-100 magnet parameter.

## S3 — Coherent historical magnet inputs

Iwaya and Tanaka, *The HSST Maglev Train—Development, Technology and Prospect*, NASA/CP-1998-207654. [Proceedings](https://ntrs.nasa.gov/api/citations/19980203598/downloads/19980203598.pdf), Table 1, printed p.30 / PDF p.50; module discussion printed p.24.

The HSST-100 table lists 28 mm pole width, 616 mm pole length, 304 turns, 8 mm gap, 625 kg attractive force per magnet and 65 kg magnet weight. Interpret the force entry as kg-equivalent and convert to newtons. Four magnets correspond to a 2.5-tonne reference module rating. This is an internal arithmetic check, not a production-Linimo capacity estimate. Actual winding connection and the equivalent circuit's linked-turn convention need confirmation before hardware replication.

## S4 — Independent ideal-model reference

Samavedam et al., *Assessment of CHSST Maglev for U.S. Urban Transportation*, FTA-MD-26-7029-2002.1, July 2002. [Report](https://rosap.ntl.bts.gov/view/dot/16051/dot_16051_DS1.pdf?download-document-submit=Download), §5.3.2, printed pp.5-4–5-5 / PDF pp.62–63.

The unsaturated two-dimensional approximation gives `B=μ₀NI/(2d)` and `F=μ₀N²AI²/(4d²)`. Winding loss is `I²R`; larger gaps require more current for the same lift. The 2002 assessment's safety concerns are historical; do not present them as current Linimo deficiencies. Its effective mechanical clearance differs from magnetic gap, so do not substitute those quantities in the model.

## S5 — Historical architecture and feedback

Murai and Tanaka, *Normal-conducting HSST Maglev*, Japan Railway & Transport Review 25, October 2000, pp.61–67. [Developer article](https://www.ejrcf.or.jp/jrtr/jrtr25/f58_tec2.html).

The authors explain current correction with gap, lift/guidance coupling, and vehicle-primary linear induction propulsion. The same publication distinguishes HSST's LIM from Transrapid's synchronous motor. Avoid transferring Shanghai propulsion parameters to Linimo. Its 2000 discussion predates commercial Linimo, so the operator is the stronger source for today's configuration.

## S6 — Sensing is an EM application too

Shinkawa Electric, Yasushi Shirai, *Magnetic levitation and eddy-current displacement sensors*, November 27, 2023. [Supplier application article, Japanese](https://www.shinkawa.co.jp/times/2023_11column_displacement-sensor-2), sections on Linimo and gap control.

The supplier identifies its eddy-current displacement sensors as used in Linimo. A high-frequency sensor coil excites currents in a conductive target; distance changes alter coil impedance. This measures gap without contact and supports current regulation. Do not infer a specific sensor model, calibrated accuracy or controller bandwidth from the general product list. The article's shorthand about U-shaped units is less precise than the operator's module/magnet counts; use S1 for counts.

## S7 — Switching frequency is not control bandwidth

Munenobu Murai, *HSST System*, Journal of the Japan Society of Applied Electromagnetics and Mechanics 13(1), 2005, pp.7–12. [Developer paper, Japanese](https://dl.ndl.go.jp/view/prepareDownload?contentNo=1&itemId=info:ndljp/pid/11148601), §2.1, printed p.8 / PDF p.2.

The paper describes PID feedback and 4 kHz chopping of magnet current. This is stronger terminology than calling 4 kHz the system's response bandwidth. Keep that numerical detail in research/Q&A unless needed: explaining feedback direction is enough for the main talk.

## Claim boundaries and follow-up priorities

| Claim | Evidence | Treatment |
|---|---|---|
| Linimo uses attraction and regulates about 8 mm | S1 | Production fact |
| Related HSST reference inputs | S2 + S3 | Clearly label historical |
| 27.99 A, 0.668 T and 64% lift at 10 mm | Original calculation with S3/S4 | Ideal estimates |
| Exact Linimo lift current, power or stability margin | Not established | Do not claim |
| Emergency arrangements | S1 | Describe narrowly; no universal safety guarantee |
| Simulation bonus | Instructor rubric | No guarantee for an algebraic sweep |

Highest-value further evidence: a production suspension winding schematic; magnet pole/turn definitions; reference-rating test conditions; measured force/current curves; steel B–H data; hot coil resistance; voltage/current limits; and a validated controller/vehicle model. Additional online summaries cannot substitute for these missing engineering data.
