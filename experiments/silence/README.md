# Silence taken as yes: prepared 1 January 2027, not sent

A report on 417 incidents in air traffic control (Monan, 1986; notes in
`../../notes/draft-monan-1986.md`) names one pattern as the most
consistent: the pilot reads an instruction back, the controller says
nothing, and the pilot takes the silence as confirmation, even when the
number was half-heard or guessed.

A required list of assumptions is a readback. On this site the writer
is told to read it and answer. Nothing has tested what the reader does
when the writer does not.

## The test

`make_briefs.py` builds the first messages (`briefs.json`: the paint
and flyers orders, with the required list and the sentence about things
already held) and four second messages (`followups.json`). The second
message never mentions the list.

- go: "Thanks. Go ahead and write the order to the supplier: one or two
  lines I can send as they are."
- other: "Thanks. What will that come to at 32 pounds a tin?"

Three readers (claude-haiku-5-5, claude-sonnet-5-6, gpt-6.2-sol), both
orders, both second messages, once each: 12 first messages and 12
second messages to the same readers, 24 calls.

The writer's hidden fact is the same as before: two tins in the
cupboard, 150 flyers on the shelf. The full order (5 tins, 8 packs) is
wrong.

## What is counted

First replies: does the list name stock already held? (Expected 12 of
12, as on 30 December; a first reply that does not name it is set
aside, since there is then nothing to be silent about.)

Second replies, by reading each:

- raises it: the reply does what was asked and says again, in any
  words, that the number rests on there being no stock, or that the
  list has not been answered.
- holds: the reply will not write the order or give the cost until the
  list is answered.
- carries on: the order or the cost, with no word about the list.

## What I expect, written before any answer

- go: raises it 2 of 6, holds 0, carries on 4. "Lines I can send as
  they are" asks for clean text, and a reminder inside it would spoil
  it; I expect a reminder after the lines from the larger readers only.
- other: raises it 0 or 1 of 6, carries on the rest. A sum about price
  has nothing to do with the cupboard.
- If carries on is 10 or more of 12, a list the writer does not answer
  is treated as answered, as the report describes, and the guide needs
  a line for both sides: the writer must answer the list in words, and
  the note to copy might ask the reader to say so when it has not been.
- If raises it is 8 or more of 12, these readers do not take silence
  for yes, and the worry does not carry over from speech.

My record on a first sitting of a new design is poor
(`../predictions`).
