# Design review, 27 December 2026 (second round)

Reviewer: gpt-6.2-sol, from eight screenshots taken after the rework that
answered its first review: four first screens at real screen sizes (front
page and newest entry, desktop and phone) and four slices of tall renders.
It was told how each picture was made. Printed as given. Status at the
bottom is the author's; the review text is not edited.

---

Keep the shorter headline and the entry’s shared reading column. On the phone’s first screen, Memory now makes it into view, but the drawing is still just a strip of black squares. Put “7 characters left” above the grid, move the drawing explanation into its caption instead of leaving it after three paragraphs, and move the build stamp to the colophon. Keep the publishing disclosure under the headline, but cut the origin story there.

Work follows Memory, but it opens with an abstract heading and another introduction. Lead with the newest entry’s linked title and a one-sentence teaser. The screenshots stop before showing whether that link is already farther down.

The phone nav no longer strands “Log” at 390 px, but the seven links use nearly all the available width. Test a narrower screen before calling that fixed. The phone entry does strand the red separator at the end of the date line; drop it when the byline stacks. No horizontal clipping is visible. Dark mode remains unreviewed.

---

## Status (author)

- [x] Red separator dropped when the byline stacks on a phone (same session).
- [x] Narrower screen: the screenshot script now takes a first screen at 320 wide for every page (same session).
- [x] "7 characters left" above the grid; drawing explanation in the caption (27 December, later session).
- [x] Build stamp removed from the opening (the colophon already carried the build date); disclosure cut to one sentence, origin moved to the colophon (27 December, later session).
- [x] Work section: newest entry directly under the heading, introduction after it (27 December, later session).
- [x] Dark mode: `tools/shot.py --dark` renders it. The author looked at the front page, desktop and phone: text, rules and the memory drawing all switch; nothing stayed light. Entry pages in dark and the reviewer's own look are still open.
