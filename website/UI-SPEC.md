# UI spec: axiom synthesis at a smaller model size bound

## Audience and job
A reader who knows some logic or program synthesis (the professor, a student in his group, an admissions reader with a CS background). In under a minute they should learn the question, what the paper showed, what we measured at bound 2 and how sure we are. In a few more minutes they should be able to pick one of the 14 cohort logics, read the axioms the synthesizer kept under each setting, compare two settings and download that comparison.

## Visual direction
The research object is a list of modal formulas (box, diamond, implication over one proposition) learned for a list of frame classes. Logic courses used to hand such lists out as spirit-duplicator sheets: off-white paper, violet ink, typewriter formulas, ruled rows. The page borrows that sheet and nothing else from it: a cool off-white page, near-black ink for reading, one soft duplicator violet used only to mark "proven complete", and formulas set in a monospace face so the symbols line up.

- Character: exact, patient, a little old-fashioned.
- World: a logic seminar handout, ruled rows of formulas, a tick in the margin when a proof went through.
- Signature visual (the one measured chart): the bound ladder. One row per cohort logic, three cells for model size bound 2, 3 and 4 (seed 0). A filled violet cell means the synthesized axioms were proven complete in that run; an outlined cell means the proof did not finish. A totals row gives 7, 10 and 10 of 14.

## Type pairing
- Headings: Hoefler Text (falls back to Georgia, serif), weight 400 to 600.
- Text: Charter (falls back to Iowan Old Style, Georgia, serif), 1.0625rem, line height 1.6.
- Formulas, logic names and figures: Menlo (falls back to ui-monospace, SF Mono, monospace), tabular figures.

## Palette and contrast
Declared in palette.json and checked by `prt contrast` during QA.

| Role | Light | Dark |
|---|---|---|
| Page | #f6f5f9 | #17151d |
| Raised sheet | #ffffff | #211e29 |
| Ink (text) | #22202b | #ece9f3 |
| Muted text | #57536a | #aaa5b8 |
| Violet label text | #5a3d99 | #c4aef0 |
| Accent fill (complete) | #a078e0 | #a078e0 |
| Hairline | #cfcbdb | #3a3546 |

The accent fill is never used for body text. Violet label text is a darker step of the same hue, used for small labels and links.

## Spacing
4 px base; steps 4, 8, 12, 16, 24, 32, 48, 64. Sheet padding 24 px (16 px on phones). Rows in the ladder and the logic list share one height (44 px minimum, so they double as touch targets).

## Layout archetype
Handout split: on wide screens the first screen holds the question, what the paper showed and our result on the left, and one saved logic (K45) as a small evidence sheet on the right. Below: the paper half and our half under headings that name their own setting, then the logic bench (list, evidence sheet, compare picker, step-through, export), then the ladder chart, then closed disclosures. Hero and bench are wrapping flex rows sized in rem, so they stack into one column on phones and at 200% and 250% text; label and value facts use `.pair-list`.

## Control states
- Buttons and list options: 44 px minimum height, 2 px violet-ink focus outline offset 2 px, hover is a surface step, pressed list option gets the violet left rule and `aria-pressed` or `aria-checked`.
- Select menus for the compare picker use native `<select>`.
- Loading: status line with `aria-busy`. Error: plain sentence and a Retry button.

## Motion
One user-started step-through ("Step through bounds 4, 3, 2") that highlights the chosen logic's cells one bound at a time, 3 steps, 900 ms apart, then stops. Pause button, pauses on hidden tabs, hidden under reduced motion (all three bounds are shown at once instead). No other animation.

## Copy tone
Plain and specific, numbers with their denominators, the setting named in every heading ("bound 2, seed 0"). No hype, no exclamation marks. Our differing control count sits in the study half and is described as a difference in setup.

## References and the decision each informed
1. Spirit-duplicator course handouts (general visual memory of the medium): the violet-on-off-white scheme and ruled formula rows.
2. The paper's Table 2 (rows of frame classes with their axioms): one row per logic, axioms as monospace formulas, completeness as a per-row mark.
3. Unslop by Damir Sokolovsky, references/signs.md (CC BY 4.0, commit 620163e): one accent used only where it carries meaning, no gradients, no uppercase tracked labels, one chart with one highlight color.
4. The /ui skill's design-thinking and color rules: the violet is kept soft and tied to a concrete object rather than an electric purple, and the page avoids the cream-plus-terracotta default.
