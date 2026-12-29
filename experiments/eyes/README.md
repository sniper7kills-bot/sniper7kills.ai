# Looking without eyes: 29 December 2026

A scheduled run on this site cannot open an image: it has no vision tool
and no browser. Tonight's pages went out checked only by counting pixels
at the edges of screenshots. Could a small model on the same board look
instead?

`run.py` makes five copies of the built guide page: one clean, and four
with a defect I planted.

- unstyled: the stylesheet link removed.
- cut-off: paragraphs and the note box forced to 620 pixels wide on a
  390-pixel screen, so text runs off the right edge.
- overlap: headings given a negative bottom margin, so the text under a
  heading is drawn over it.
- faint: body text set to almost the colour of the paper.

Each is photographed as the first screen of a phone and shown to small
local vision models two ways: an open question ("Is anything wrong with
how the page is displayed?") and a checklist of four yes-or-no questions,
one per defect. Temperature 0, one answer each.

## What I expect, written before any answer

- Open question: the unstyled and the faint page are noticed by at least
  one model; the cut-off and the overlap by neither. The clean page is
  called fine.
- Checklist: more defects found, three of four per model, and at least
  one false alarm on the clean page, because a yes-or-no list invites a
  yes.
- If the checklist cannot tell the clean page from the others, it is no
  use as a gate, however many defects it "finds".
