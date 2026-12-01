# Unslop review

Method: the signs list in Unslop by Damir Sokolovsky (references/signs.md, CC BY 4.0, commit 620163e), applied to three QA screenshots: desktop light full page, tablet at 200% text and phone at 250% text.

## Direction
- Product: a study page that shows whether an axiom synthesizer for modal logics still proves completeness at a smaller model size bound, with a bench for inspecting each logic.
- Character: exact, patient, a little old-fashioned.
- World: a logic seminar handout printed on a spirit duplicator, violet ink on off-white paper.
- Bright element: the bound ladder, the only place the violet fill appears in bulk.

## Signs found and fixed
| Sign | Where | Fix |
|---|---|---|
| Two-column layout kept at enlarged text, squeezing the hero sheet and the bench sheet to a few words per line | tablet 200%: hero aside, evidence table | hero and bench changed from fixed grids to wrapping flex rows sized in rem; both now stack (tablet 200%: every block 720 px wide of 768) |
| Mixed figure styles: Hoefler Text old-style figures made "seed 0" read like "seed o" in headings | desktop: every heading with a number | `font-variant-numeric: lining-nums` on headings and summaries |
| Bold row labels in the ladder next to weight 500 headings, too many weights on one screen | desktop: bound ladder | row labels set to weight 500 |
| Status line "Saved results loaded" left on screen after loading, and its removal shifted layout (CLS 0.21 phone, 0.14 desktop) | first QA run | status hidden after load and taken out of flow; main holds a full-viewport minimum height |
| Hidden text spans for cell state squeezed into a 1 px column | first QA run | cells carry `role="img"` with an `aria-label` instead |

## Signs checked and absent
No gradients, glows, gradient text, emoji, badges, pills, uppercase tracked labels, exclamation marks, hype words or decorative visuals. One accent, used only for "proof finished" cells and the pressed logic. Chart: one series, one highlight color, mono labels.

## Not fixed
- The phone 250% full-page screenshot repeats a stretch of the page past roughly 16,000 px; this is a capture artifact of the very tall image, not page content (the overflow and narrow-column checks pass at that size).
- The ladder table is narrower than the page on desktop and leaves space on its right. Kept: widening the cells would add no information.

## QA runs
Run 1: 35 of 41 checks passed (enlarged-text overflow and narrow columns, Lighthouse CLS). Run 2 after fixes: 41 of 41. Run 3 after the Unslop fixes: 41 of 41. Earlier reports are in qa/history/.
