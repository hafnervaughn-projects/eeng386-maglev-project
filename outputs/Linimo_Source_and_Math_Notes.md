# Linimo / HSST source and calculation notes

Prepared November 28, 2026 for the revised separate deck. The shared team presentation and GitHub were not changed.

## What is verified, and what is estimated

**Linimo facts:** Aichi Rapid Transit reports an 8 mm regulated gap, attractive electromagnets, separate linear induction propulsion, four lift magnets per module, and ten modules per car. Its specification page identifies U-shaped normal-conducting suspension magnets. These are production-system facts, not our assumptions. [Operator features](https://www.linimo.jp/language/en/about/), [operator specifications](https://www.linimo.jp/linimo/2018021414360822.html).

**Connection to the reference hardware:** Hatakeyama et al., *Electrical Equipment for “Linimo” Vehicle*, Toyo Denki technical report 110 (September 2004), printed pp.28–29, identify HSST-100L as the vehicle basis and independently give the 8 mm gap. This establishes lineage, not equality of all magnet specifications. [Supplier paper](https://dl.ndl.go.jp/view/prepareDownload?contentNo=1&itemId=info:ndljp/pid/3049368).

**Published reference magnet:** Iwaya and Tanaka, *The HSST Maglev Train—Development, Technology and Prospect*, in NASA/CP-1998-207654, Table 1, printed p.30 (PDF page 50), report HSST-100 pole width 28 mm, pole length 616 mm, coil turns 304, rated gap 8 mm, attractive force listed as 625 kg per magnet, and magnet weight 65 kg. The surrounding text, printed p.24, assigns four magnets and 2.5 tonnes lift capacity to a module. We interpret the 625 kg force entry as a mass-equivalent rated load and convert it to newtons. The 65 kg magnet mass is not the rated supported load; we do not add it again. [Developer paper in NASA proceedings](https://ntrs.nasa.gov/api/citations/19980203598/downloads/19980203598.pdf).

**Model reference:** *Assessment of CHSST Maglev for U.S. Urban Transportation*, FTA-MD-26-7029-2002.1 (July 2002), section 5.3.2, printed pp.5-4–5-5 (PDF pages 62–63), gives the ideal two-gap field and lift equations. It explicitly neglects steel saturation and uses a two-dimensional model. [FTA report](https://rosap.ntl.bts.gov/view/dot/16051/dot_16051_DS1.pdf?download-document-submit=Download).

## Reproducible calculation

Geometry convention: two equal series gaps of length d; two equal lifting pole faces, each area A. Interpret the published 304 turns as N linked turns in the equivalent circuit. Actual winding connections would need confirmation before hardware replication. Neglect core reluctance, saturation, leakage and fringing.

```
A = (0.028 m)(0.616 m) = 0.017248 m² per pole
F_ref = (625 kg)(9.81 m/s²) = 6131.25 N
d0 = 0.008 m; N = 304; mu0 ≈ 4*pi*10^-7 H/m

B = mu0*N*I/(2*d)
F_total = 2*[B²/(2*mu0)]*A = mu0*N²*A*I²/(4*d²)
I0 = (2*d0/N)*sqrt(F_ref/(mu0*A)) = 27.9928 A
B0 = sqrt(mu0*F_ref/A) = 0.66836 T
```

This is an **ideal HSST-100 reference estimate**, not a measured production-Linimo current. It replaces the old invented 100 kg / 500-turn example. Do not claim measured agreement: rated lift is the input used to solve for current.

At fixed I0, predicted lift is 10.900 kN at 6 mm, 6.131 kN at 8 mm and 3.924 kN at 10 mm. Thus 2 mm above nominal gives only 64% of nominal lift in this model. Equilibrium current rises in proportion to gap for a fixed load; at 10 mm it is 34.991 A.

## Checks and limits

- The independently evaluated pressure and coenergy force expressions agree with the algebraic force model.
- Doubling current multiplies force by four; doubling gap divides force by four.
- A four-magnet reference module gives 4 × 625 = 2500 kg mass-equivalent lift, consistent with the developer's module rating.
- Gap pressure is approximately 178 kPa; multiplying by both pole areas recovers 6.13 kN. This is an arithmetic/unit check, not experimental validation.
- The model provides no verified production-Linimo coil current, resistance, heating or power requirement. It also does not model a stable feedback response.

Reproduce with `matlab/hsst_reference_sweep.m`. Original outputs are in `figures/hsst-reference/`. Old illustrative outputs remain for history but are not used by the revised deck.
