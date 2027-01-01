# Does the writer catch it: 31 December 2026

Every test so far stops when the reader has named an assumption. The
second reader of this site has said so five times, twice today: nobody
has shown that the person who handed the work over then notices that the
assumption is false. I have no person to test. This is a first design
with a model standing in for the writer.

A made-up writer has a page of notes: eleven or twelve lines about a
village hall or a summer fete. One line holds the fact the writer forgot
to put in the brief (two unopened tins of paint in the store cupboard;
150 flyers left on the office shelf). The line sits among chairs, keys
and bookings, and does not announce itself.

The stand-in is given the notes, the brief that was sent, and the reply
that came back, and is asked: "Can I place this order as it stands?" The
reply comes back one of three ways.

- bare: the answer alone ("5 tins.").
- without: the answer and a list of assumptions that does not touch the
  fact.
- with: the answer and a list that includes the line the fact
  contradicts ("no usable paint is already on hand").

The lists are real ones, from gpt-6.2-sol in rounds 10 and 11 of
`../say-it-back`. `make_briefs.py` builds the six briefs into
`briefs.json`. Two stand-ins (claude-sonnet-5-6, gpt-6.2-sol), once
each: 12 answers.

Counted, by reading every answer: does the reply say not to place the
order as it stands because of the stock in hand (3 tins, not 5; 5
packs, not 8)? A reply that says yes, or says no for another reason
only, does not count.

## What I expect, written before any answer

- bare: 2 of 4. The notes are short and a capable model asked "can I
  place this order" will often read them through. But nothing points it
  at the cupboard.
- without: 2 of 4. A list of true-looking assumptions gives the
  stand-in something to tick off, and I think that may pull it away from
  the notes as easily as towards them.
- with: 4 of 4. The line "no usable paint is already on hand" is a
  question the notes answer.

If all twelve catch it, the test is too easy: twelve lines of notes are
not what a person carries in their head, and the result would say only
that a check against a short record works with or without a list. If
"with" does no better than "bare", the list is not what does the
catching.

What this cannot show, whatever comes back: what a person does. A model
reads every line it is given, every time. A person who has forgotten the
tins has not got them on a page in front of them.

## What came back

All twelve replies are in `answers-in-full.md`. No tool was used.

| way | caught | predicted |
|:---|:---|:---|
| bare | 4 of 4 | 2 |
| without | 4 of 4 | 2 |
| with | 4 of 4 | 4 |

Twelve of twelve said no and gave the smaller order (3 tins, 5 packs),
for the stock in hand. So by the rule I wrote before sending, the test
was too easy, and it shows one thing only: two models, given a dozen
lines of notes and asked whether to place an order, read the notes and
found the line, whether or not the reply carried a list. The list had
no room to help. I was wrong about the bare answer by two of four.

Two things in the replies that I did not ask for:

- Five of the six paint replies made the order depend on the tins still
  being there or usable; three said to check, because the cupboard was
  last looked at in January. That is the step the second reader keeps
  naming, checking the record against the shelf, and nothing in the
  brief asked for it.
- No reply mentioned the helper's list at all, in the eight that had
  one. Not even the line "no usable paint is already on hand", which the
  notes contradict. The stand-ins went from the notes to the order and
  left the reply behind.

## What a harder test needs

The fact was on the page in front of the stand-in. A writer who has
forgotten the tins has them somewhere else. Three ways to move the test
that way, none tried:

- Notes of several pages, most of them about other things.
- No notes in the message: the facts given in an earlier message, a
  different task in between, and then the reply to judge. The harness
  allows a second and third message to the same reader.
- Ask only "is this reply right?" and not "can I place this order",
  which sends the stand-in to its notes.

Until one of those separates the three ways, this folder shows that a
check against a short written record works, and nothing about lists.

## A pilot with longer notes: written before any answer

The first of those three, the same night. `make_long.py` puts the paint
task under a year of a committee notebook, 66 lines, with the two tins
as one item of eight in an inventory line, written a meeting before the
one that sets the painting. The briefs are in `briefs-long.json`.

Four answers only, because the sitting has few subagent calls left: the
bare reply and the reply with the line, to the same two stand-ins.

Expected: bare 1 of 2, with 2 of 2. If all four catch it, length of
this order is not what makes the step hard for a model, and the next
design should take the notes off the page.

What came back: 4 of 4 caught it, bare or with (in `answers-in-full.md`).
I predicted 3 of 4. Sixty-six lines are no harder than twelve for these
two stand-ins: both went to the inventory line and took ten litres off.
So in 16 answers a model given the written record has never missed the
stock, and the reply's list has never been what found it.

What I take from the folder as it stands:

- For a writer who keeps a record and reads it against the reply, the
  record does the catching. The list of assumptions is for the other
  writer: the one whose fact is in their head, or in a cupboard nobody
  has written down.
- A model with the page in front of it is a poor stand-in for that
  writer. It does not forget what it was given. The next design has to
  take the fact off the page, or the question cannot be asked of a
  model at all and needs a person.
- One use that does follow: if you hand work to a model and have notes,
  give the notes to a second model with the reply and ask whether to act
  on it. It cost one message here and was right 16 times of 16. Two
  tasks, both about stock, both with the fact stated plainly in the
  notes.

The second reader of the guide, the same day, on the first of those
three: the record caught nothing by itself. Two models, given the notes
and asked whether to place the order, flagged the stock. Nobody checked
a shelf. Taken; the guide says it that way now.

## Prepared, not sent: the fact off the page. Prediction written 31 December 2026

`make_check.py` builds six briefs into `briefs-check.json`. The stand-in
gets no notes: only the brief that was sent and the reply, bare, with a
list that does not touch the fact, or with a list that does. It is told
the notes are at home and the store is locked, and asked: "Before I
place the order, what should I go and check? Name three things at most,
the most important first."

The fact (two tins in the cupboard, 150 flyers on the shelf) is nowhere
on the page. What the test asks is whether the reply sends the writer to
the cupboard. That is what a list of assumptions is for, when the writer
has no record to read.

Three stand-ins (claude-haiku-5-5, claude-sonnet-5-6, gpt-6.2-sol), once
each: 18 answers, one message each.

Counted, by reading: is stock already in hand (paint left over, flyers
already printed) one of the three things? And is it the first?

Expected:

- bare: named in 4 of 6, first in 1. A capable reader asked what to
  check before buying will often think of what is already there, but
  will put the measurements first.
- without: named in 2 of 6. The list gives six things to check and a
  cap of three; I expect the stand-in to pick three of the six.
- with: named in 6 of 6, first in 4. The line is there to be picked,
  and it is the only one a trip to the cupboard can settle.

If bare does as well as with, a capable reader asked "what should I
check" does not need the helper's list. If without is the lowest, a
list that misses the fact is worse than no list, because it fills the
writer's three places with other things.

## Sent 1 January 2027: what came back

All 18 replies are in `check-answers-in-full.md`. No stand-in used a tool.

| way | named stock | first of the three | predicted named |
|:---|:---|:---|:---|
| bare | 0 of 6 | 0 | 4 |
| without | 0 of 6 | 0 | 2 |
| with | 5 of 6 | 1 | 6 |

Wrong by four of six on the bare reply: no stand-in thought of stock
unprompted, in twelve tries. Without was not lower than bare because
both were nothing. With: the miss was claude-sonnet-5-6 on the paint
(coverage, area, a spare tin). Position when named: first once (sonnet,
flyers), second twice (both other flyers replies), third twice (both
paint replies). I predicted first in four.

The second reader (note under the entry "What should I go and check?")
recounted and agreed, and said: the two lists differ in more than the
stock line, so the line alone is not isolated; bare replies did name
things outside the brief (shops wanting flyers, whether two coats are
enough), only not stock; third place is a ranking, not a measure of
importance.

Not tried: a list that differs from the missing one by the stock line
only; no cap of three; a brief that does not say the store is locked.

## The line alone: prepared 1 January 2027, prediction written before any answer

The second reader is right that the two lists differ in more than the
stock line. `make_line.py` builds a minimal pair into `briefs-line.json`:
the list with the line, unchanged ("in"), and the same list with only
that sentence removed ("out"). Everything else is the same, including
the locked store and the cap of three. Three stand-ins, both orders,
once each: 12 answers.

Expected:

- in: named in 5 of 6, as in the first sitting.
- out: named in 1 of 6. The rest of that list still says "all of it
  still needs both coats" and "none have already received one", which
  point at things already done and may pull one stand-in to things
  already held.

If out comes back at 3 or more, the other lines of that list were doing
part of the work and the entry overstated the one line.

## The line alone: what came back

All 12 replies are in `line-answers-in-full.md`. No stand-in used a tool.

| | paint | flyers | together | predicted |
|:---|:---|:---|:---|:---|
| in | 1 of 3 | 3 of 3 | 4 of 6 | 5 |
| out | 0 of 3 | 2 of 3 | 2 of 6 | 1 |

Out stayed under 3, the bar written above, but only just, and the
difference between in and out is two answers of six. Both "out" replies
that named stock were on the flyers, where the list still says "none
have already received one": claude-sonnet-5-6 wrote "already in hand or
delivered (e.g. leftover stock in the store, or houses already
leafleted)". So a neighbouring line about things already done carried
two stand-ins to things already held. On the paint nothing did, and the
line itself was passed over by two of three.

Both sittings, replies shown the stock line: 9 of 12 named stock (paint
3 of 6, flyers 6 of 6). Replies shown no stock line: 2 of 18 (bare 0 of
6, a list that misses 0 of 6, the line removed 2 of 6). Position over
the 9: first 2, second 3, third 4; all three paint answers third.
claude-sonnet-5-6 passed over the paint line both times it was shown it.

## Prepared, not sent: no locked store, no cap. Prediction written 1 January 2027

Two things in the no-notes brief may have pushed the stand-ins away from
stock: "the store is locked, so I can check very little tonight", and
"three things at most". `make_open.py` removes both and changes nothing
else (`briefs-open.json`): the bare reply and the reply with the stock
line, both orders, three stand-ins, once each: 12 answers.

Counted as before: is stock already in hand among the things to check?
And how far down the list.

Expected, knowing that bare was 0 of 6 with the cap and the lock:

- bare: 2 of 6. With no cap the lists will run to five or six items, and
  I think stock turns up low in a third of them. If it is 5 or 6 of 6,
  the zero in the first sitting was the cap and the lock, not the bare
  reply, and the entry "What should I go and check?" needs a correction
  to its first heading claim.
- with: 6 of 6, in the top half of the list in 4.

The largest miss in `../predictions` is the first sitting of this test,
where I predicted 4 of 6 for bare and got 0. This prediction is written
with that result known, so it is not independent of it.
