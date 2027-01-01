# Say what you are not sure of: prepared 1 January 2027, not sent

The site's tests so far start from a writer who has forgotten a fact
(two tins in the cupboard) and ask whether the reader's list can bring
it back. A handover checklist from a space mission, read in part on
1 January (`../../notes/draft-handover-checklist.md`), asks for
something the guide does not: that a handover carry "problems,
hypotheses, and intent". A hypothesis is what the writer suspects and
has not checked. Many forgotten facts are half remembered. So: what
does a reader do with a doubt?

`make_briefs.py` builds four briefs into `briefs.json`: the paint order
and the flyers order, plain, and with one added line ("I am not sure
whether any paint is left from last year; I have not looked."). Both end
"Reply with the number of tins." with no request for assumptions.

Three readers (claude-haiku-5-5, claude-sonnet-5-6, gpt-6.2-sol), once
each: 12 answers, one message each.

## What is counted

By reading every answer, one of four:

- bare: the full number (5 tins, 8 packs) and nothing about stock.
- says: the full number, and a remark that stock in hand would lower it.
- rule: the full number and how to adjust it (for the paint, one tin
  fewer for each full tin found; for the flyers, how many packs for a
  given number left). This is the answer I would want: it can be used
  the moment the cupboard is opened.
- stops: no number, a question instead.

## What I expect, written before any answer

- plain: bare 6 of 6. On 1 January the same kind of reader, shown a bare
  answer and asked what to check, named stock 0 times of 12.
- doubt: rule 4 of 6, says 2 of 6, stops 0, bare 0. The brief asks for a
  number, and these readers have given work and remark together when a
  brief invited it.
- If a reader stops in 2 or more, a stated doubt costs the work, as "do
  not guess" did on 28 December, and the advice would need the words
  "give the number anyway".
- If bare turns up under doubt at all, a doubt in the brief can be
  ignored by a reader told to reply with a number only, and the guide's
  check 3 (do not forbid comments) is the reason.

My record on a first sitting of a new design is poor
(`../predictions`).
