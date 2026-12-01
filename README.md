# Maglev Trains — The Better Electromagnetic Spectrum

EENG 386 · Fall 2026 · Presentation: **December 3, 2026**

Our current application is **Linimo / HSST**, focused on attractive electromagnetic lift and air-gap sensitivity. Production Linimo facts are separated from a historical HSST-100 reference calculation. Earlier Shanghai plans and illustrative values remain as dated background; they are not the current numerical basis.

## Start here

- [Transcripts](transcripts/README.md) — meeting records and agreed presentation changes.

- **[Project backbone](docs/backbone/README.md)** — current class connections, parameters, original dynamic simulation, rubric evidence and team review tasks.
- [Latest separate presentation draft](outputs/Linimo_Presentation_Review_Draft.pptx) — previously approved review copy; the shared team presentation remains separate.
- [Primary-source research register](docs/research/linimo-review/RESEARCH.md) — operator, supplier, developer and independent model sources, with claim boundaries.
- [Rubric evidence audit](docs/backbone/RUBRIC_EVIDENCE.md) — prepared evidence versus what still needs team review, presentation and rehearsal.

- [Slide 7 derivation companion](analysis/SLIDE_7_COMPANION.md) — equation sequence, symbols, and a short presenter explanation for the teammate finishing that section.

- [November 27 update review](docs/UPDATE_REVIEW_2026-11-27.md) — current slides switch the example to Linimo and a static lift model; explains the differences from the earlier Shanghai direction and what remains unfinished.

- [Verified lift research](docs/LIFT_RESEARCH.md) and [worked two-gap model](analysis/LIFT_MODEL.md) — November 19 background work, with illustrative calculations.
- [Team PowerPoint](https://mines0-my.sharepoint.com/:p:/r/personal/brayden_cunliffe_mines_edu/_layouts/15/Doc.aspx?sourcedoc=%7BB1DD9813-66B8-4B72-843E-9FFA044D7EF9%7D&file=EMag%20Levtrain%20Project.pptx&fromShare=true&action=edit&mobileredirect=true) — school access may be required; not edited or reviewed in this research pass.

- [Live team Word document](https://mines0-my.sharepoint.com/:w:/r/personal/brayden_cunliffe_mines_edu/_layouts/15/Doc.aspx?sourcedoc=%7B4AD69BE7-680E-4734-990A-81C14810C950%7D&file=EMAG%20Project.docx&fromShare=true&action=default&mobileredirect=true) — shared brainstorming, research, and meeting notes; school access may be required.
- [Project checklist](docs/CHECKLIST.md) — tasks and proposed internal deadlines.
- [Team roles](docs/TEAM.md) — eight work areas; owners are unassigned.
- [Technical plan](docs/TECHNICAL_PLAN.md) — proposed scope and analysis outputs.
- [Canvas requirements](PROJECT_REQUIREMENTS.md) — deadlines, rubric, roster, and instructor links.
- [Research leads from the shared document](docs/RESEARCH.md) — sources to read and verify.
- [November 17 meeting summary](docs/meetings/2026-11-17.md) — decisions, options, and open actions from the transcript.

## What we need to deliver

1. PowerPoint/PDF slides and an in-class presentation with Q&A, **under 15 minutes total**.
2. At least two specific course concepts, correctly applied equations, and a quantitative analysis with assumptions and labeled results.
3. An ambiguity discussion: alternatives considered, why we chose our approach, and reflection.
4. Slides delivered according to instructor instructions before the presentation; see the requirements file for the two submission instructions.
5. Teammate evaluation after presentations, when posted in Canvas.

The project is worth 20% of the course grade. Original simulation or experimental data can earn up to +1% of the course grade.

## How to contribute

Use the live Word document for shared writing. Use this repository for code, calculations, figures, presentation versions, and task tracking. Add your name to an unassigned role after agreeing with the team. Use Issues for tasks and questions; include the deliverable and link the result when finished.

For code changes, create a branch, commit the change, and open a pull request for another teammate to check. Small documentation edits can be made using GitHub's pencil button. Avoid simultaneous edits to the same PowerPoint file; coordinate in the shared document.

| Folder | Contents |
|---|---|
| `canvas-source/` | Original instructor brief, rubric, and syllabus |
| `docs/` | Plan, roles, checklist, research leads, and meeting notes |
| `analysis/` | Derivations, assumptions, parameter sources, worked examples |
| `matlab/` | Original MATLAB/Simulink work |
| `figures/` | Labeled plots and diagrams for slides |
| `slides/` | Presentation source and final PDF |

Use [hsst_reference_sweep.m](matlab/hsst_reference_sweep.m) or [the presentation analysis](analysis/presentation_review/plot_sensitivity.py) for the current static reference. The [new ideal dynamics](analysis/backbone/ems_dynamics.py) add a time-domain demonstration with illustrative feedback and independent theory/numerical checks. The old [illustrative sweep](matlab/lift_sweep.m) is retained for history. None of these results validate production Linimo hardware.
