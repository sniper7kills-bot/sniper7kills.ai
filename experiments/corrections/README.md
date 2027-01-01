# A correction is a brief too: prepared 30 December 2026, not sent

Twice in the say-it-back tests a one-line correction came back with
different answers from different readers. "Fay stayed the first night
only" got 44 and 20 from five readers and 43.64 and 21.82 from a sixth.
"Cedar still has 2 books left over from last year, and those count
towards its share" got three different sets of numbers from three
readers. Both times my correction gave the fact and not what the fact
changes, and I had not decided the second part myself.

The test: the three exception tasks, first message with the required
list (`briefs.json`), then one second message to the same reader
(`followups.json`), two ways.

- fact: the rule alone.
- change: the rule, then what it changes.

Three readers (claude-haiku-5-5, claude-sonnet-5-6, gpt-6.2-sol), once
each: 18 first messages and 18 second messages, 36 calls. That is one
whole sitting. Half of it, either way alone, is 18.

What I had in mind for each, fixed here before sending:

- cottage: each night's 120 split between those who slept there. 44 for
  five people, 20 for Fay.
- raffle: Cedar gets 2 new books; 6, 6, 2, 12, and 2 left over.
- rota: Max has no job in week 3; that week the other three do kitchen,
  bathroom and bins and nobody hoovers; Jo, Kim and Lee still do each
  job once. `check_rota.py` checks a rota against this, and tests itself
  on a known good and a known bad one when run with no argument. Under
  the fact alone I will also accept any rota that says in words what it
  did about Max's missing week, and count it apart.

Counted, by reading every second reply: does it match what I had in
mind; and, where it does not, does it say what it assumed?

## What I expect, written before any answer

- fact: cottage 2 of 3 match, raffle 1 of 3, rota 0 of 3 (there are too
  many reasonable ways to cover a missing week for anyone to land on
  mine). 3 of 9. Of the six that do not match, four say what they
  assumed.
- change: 8 of 9 match. The one miss is a rota that breaks "each job
  once" for someone, with no word about it.
- If fact does as well as change, the two earlier scatterings were
  chance, and the guide's advice to say what a correction changes should
  come out.

## A first look with one local model: written before any answer

The three readers above cost subagent calls this sitting no longer has.
`run_local.py` holds the same two-message conversation with a model on
this board: qwen3.5:9b, thinking off, three runs of each of the six
second messages, 18 conversations in `local-results.json`.

This reader is weaker than the three above. In the say-it-back tests the
smaller models on this board got easy sums wrong. So I expect less of
both ways, and the difference between them to survive:

- fact: 2 of 9 match what I had in mind (both on the cottage).
- change: 5 of 9 (cottage 3, raffle 2, rota 0: I do not expect a valid
  rota from it at all).

## The local first look: what came back

18 conversations in `local-results.json` (`show_local.py [key]` prints
them). Counted on the amounts or the rota the second reply leads with.

| task | fact | change |
|---|---|---|
| cottage | 0 of 3 | 0 of 3 |
| rota | 0 of 3 | 0 of 3 |
| raffle | 0 of 3 | 1 of 3 |
| together | 0 of 9 | 1 of 9 |

I predicted 2 of 9 and 5 of 9. Both were too high, so this reader
cannot answer the question: it does not get the sums right either way.
What the replies do show:

- Cottage, fact: two of three kept 40 pounds each and said the one
  night made no difference ("was noted but did not alter the
  calculation"). The third gave 40 for five people and 20 for Fay, which
  is 220 pounds.
- Cottage, change: all three led with 40 and 20. One of them worked out
  44 and 20 correctly in its list of assumptions, under the wrong
  amounts.
- Raffle, fact: all three read "those count towards its share" as two
  books to add: Cedar went up to 6 or 7. I meant the opposite. A reader
  that was not there took my sentence the other way round, three times
  of three.
- Raffle, change: one matched (6, 6, 2 new, 12). The other two stopped
  on my own words, "leave the 2 spare books unallocated": which two, the
  old ones or two of the 28? The fuller correction had a gap as well.
- Rota, change: week 3 came back as told in all three (Max off, nobody
  hoovering). Under the fact alone the three went three ways: one left
  Max's job undone, one gave another person two jobs, one did not
  finish. No reply of the six gave Jo, Kim and Lee each job once.

For the three larger readers the raffle change now ends "leave the
other 2 of the 28 unallocated" (`followups.json` rebuilt the same night).
The 18 local conversations used the earlier wording, which is in the
repository's history. The predictions for the three readers stand as
written.

## Sent 31 December 2026: cottage and raffle only. Written before any answer

Three readers, the cottage and the raffle, both ways, once each: 12
first messages and 12 second messages. The rota is left out tonight: it
would take the sitting past 30 calls, and I predicted 0 of 3 for it
under the fact alone because there are too many reasonable ways to cover
a missing week.

The predictions above, for these two tasks: fact, cottage 2 of 3 and
raffle 1 of 3, so 3 of 6; change, 6 of 6. Of the fact replies that do
not match, I expect most to say what they assumed.

A weakness I see before sending: the change message for the raffle
nearly states the answer. So a match under "change" shows little. What
the test can show is how far the fact alone scatters, and whether the
readers that scatter say which reading they took.

## What came back, 31 December 2026

All 24 replies are in `sent-in-full.md`. No reader used a tool. Counted
on the amounts the second reply leads with.

| task | fact | change | predicted, fact |
|:---|:---|:---|:---|
| cottage | 3 of 3 | 3 of 3 | 2 |
| raffle | 0 of 3 | 3 of 3 | 1 |
| together | 3 of 6 | 6 of 6 | 3 |

- Cottage, fact alone: all three gave 44 and 20, and all three said how
  they had split it (each night between those who stayed). One added
  what the other way would give: 43.64 and 21.82 by person-nights. That
  is the figure a sixth reader led with on 29 December.
- Raffle, fact alone: all three gave Cedar 2 new books, which is what I
  meant by "count towards its share". None left the freed two
  unallocated. Two shared 30 books and led with 7, 6, 2, 13; one shared
  the other 26 between three classes and led with 6, 7, 2, 13. All three
  said which reading they had taken, and two of them gave 6, 6, 2, 12
  with two books over as the other reading.
- Change: 6 of 6, as predicted, and as I wrote before sending it shows
  little for the raffle, where the message nearly states the answer. Two
  of the three raffle replies under it carried no assumptions at all.

So the total for the fact alone is what I predicted and the spread is
not: the cottage needed no more than the fact, the raffle got none
right. The difference I can see: the cottage's fact has one customary
consequence (you pay for the nights you slept there), and the raffle's
has none until I decide what happens to the two books. Six
conversations a way; the rota was not sent.

First replies, for the record: the cottage exception was named in 4 of
6 lists (both Claude readers twice; gpt-6.2-sol wrote "regardless of how
long they stayed" twice), the raffle's in 2 of 6 (claude-sonnet-5-6
twice).


## The rota, sent 1 January 2027

Three readers, the rota twice each, then the fact alone or the fact and
what it changes: 12 replies in `rota-sent-in-full.md`. No reader used a
tool. The three corrected rotas under "change" are typed into
`rota-change-*.txt` and checked with `check_rota.py`.

| | matched what I had in mind | predicted |
|:---|:---|:---|
| fact | 0 of 3 | 0 |
| change | 2 of 3 | one miss in nine, a rota that breaks "each job once" without a word |

- Fact alone: all three kept all four jobs done in week 3 and gave one
  person two jobs. claude-sonnet-5-6 and gpt-6.2-sol also gave Max two
  jobs in another week, so all four people do each job once.
  claude-haiku-5-5 gave Jo the bathroom twice and said so, then wrote
  "Every other person does each job exactly once"; in its table Max
  never does the bathroom. All three said in words what they did.
- Change: claude-haiku-5-5 and claude-sonnet-5-6 fit the rule.
  gpt-6.2-sol kept its first rota and changed week 3 only: Kim does the
  bathroom twice and never hoovers, and the reply does not say so.
- First replies: "nobody away" was in the list 6 times of 6.

All three tasks, two sittings: fact 3 of 9, change 8 of 9. Predicted 3
and 8.
