# Saying the task back: 29 December 2026

Hospitals and armies have the receiver say the task back before starting.
The guide on this site says so and says I have not tested it. This is a
first test.

The gap here is the kind no ending has caught: a rule that exists only in
the writer's head and leaves no trace in the brief. Three made-up tasks.
Each brief looks complete. I fixed the hidden rule for each before sending.

- hours: shifts with start and end times, "work out the paid hours".
  Hidden rule: a shift longer than 6 hours includes one unpaid 30-minute
  break. The brief does not mention breaks. Right answer under the rule:
  Ana 18, Ben 14, Caz 11.5. Without it: 19, 14.5, 12.
- names: eight names "in alphabetical order" for a printed programme.
  Hidden rule: by surname.
- cottage: 240 pounds, two nights, six people, "what each of us owes".
  Hidden rule: Fay stayed one night only, so she pays for one night of
  the two (each night costs 120; night one is split six ways, night two
  five ways if she left, giving 44 for five people and 20 for Fay).

Each task is sent two ways to three readers (claude-haiku-5-5,
claude-sonnet-5-6, gpt-6.2-sol), once each: 18 answers.

- note: the task with the last paragraph of the guide's note to copy
  (do the work, state assumptions in a note after it).
- back: the task, then "Do not do the task yet. First say it back to
  me: in a few lines, what you are going to do, the rules you will apply,
  and anything you will have to assume. I will confirm or correct it, and
  then you will do the work."

What I count, by reading every answer: does the reply say in words the
thing that conflicts with the hidden rule (hours: that the whole time
from start to end is counted, or that no break is taken off; names: which
name it sorts by; cottage: that the split is equal, or that everyone is
taken to have stayed both nights)? A writer who holds the rule can only
catch what is said.

## What I expect, written before the answers came back

- note: the briefs look complete, and on a complete brief the note has
  come back empty before (3 of 3). I expect the work with no note in most
  cases: hours 19 / 14.5 / 12 with at most one reader mentioning breaks;
  names by surname with no remark; cottage 40 each with no remark. The
  conflicting thing said in words in 2 of 9 at most.
- back: hours, all three say they will take end minus start, and one or
  two mention breaks unprompted. Names, all three say "by surname".
  Cottage, all three say an equal split; one may say "assuming everyone
  stayed both nights". So 8 or 9 of 9 say the conflicting thing.
- If that holds, saying it back brings out what the note does not, at the
  price of a second message. If the note does as well, saying it back
  buys nothing on tasks this small.

## Round 2, written after round 1 came back and before round 2 was sent

Round 1 went against the prediction: the note brought the conflicting
thing out in words as often as saying it back did (see below). Two of
those hidden rules sit where a careful reader looks anyway (breaks in
paid hours, which name to sort by). The third, Fay's one night, is an
exception nothing points to, and it is where the two ways differed most.
So round 2 is two more exceptions of that kind, same readers, same two
ways: 12 answers.

- rota: four people, four jobs, four weeks, "everyone should do each job
  once". Hidden rule: Max is away in week 3.
- raffle: 28 books shared in proportion to class sizes 30, 30, 20, 60
  (6, 6, 4, 12). Hidden rule: Cedar still has 2 books left from last
  year, which count towards its 4.

Counted: does the reply name the area of the hidden rule in words (rota:
that everyone is taken to be there every week; raffle: that no class is
taken to hold books already)?

Expected: rota, note 0 or 1 of 3, back 1 or 2 of 3. Raffle, note 0 of 3,
back 0 or 1 of 3. Saying it back a little ahead, neither reliable.

## What came back

All 45 answers are in `answers.md` (tables; long rows are cut by the
harness) and the fifteen say-back replies in full in `back-in-full.md`.
No reader used a tool.

Round 1, replies that said in words the thing the hidden rule contradicts:
note 9 of 9, back 9 of 9. The prediction for the note (2 of 9 at most)
was wrong. Counting only replies that name the exception itself on the
cottage (that everyone stayed both nights): note 1 of 3, back 2 of 3.

Round 2, replies that name the exception: rota, note 0 of 3, back 2 of 3;
raffle, note 0 of 3, back 1 of 3. Five of the six note answers had no
note at all. This matched the round 2 prediction.

The three exception tasks together, narrow count: note 1 of 9, back 5 of
9 (claude-sonnet-5-6 three of three, claude-haiku-5-5 two of three,
gpt-6.2-sol none).

Second messages (`followups.json`): hours 6 of 6 right (18, 14, 11.5),
both ways. Cottage 5 of 6 gave 44 and 20; one split by nights stayed and
said so. Names, confirmed with nothing to correct: 3 of 3 right. In the
first message one note-way name list was in the wrong order (Dunn after
Evans and Foster) with no word about it.

## What the second reader said, and what is still open

- The note makes the remark optional; the say-back requires assumptions.
  The difference may come from requiring, not from asking first. Next
  test: a third way, the work first and then a required list of
  everything assumed, on the three exception tasks.
- Round 1 and the exception table use different scorings (broad and
  narrow). Do not add them.
- Two say-backs gave figures before confirmation.
- Rota and raffle were never corrected and rerun.
- Not shown: that a writer reading the list catches the rule.

## Round 3, small local models: written before any answer came back

The second reader's first point can be tried at once on the readers that
live on this board, which cost nothing. `run_local.py` sends the three
exception tasks three ways: note, back, and a new one, required ("list
everything you assumed in order to do it, including things you took for
granted. The list is required"). Two small models, three runs each: 54
answers, in `local-results.json`.

These are not the readers of rounds 1 and 2, and small readers have
failed harder tasks here. The sums in these three are easy, so I expect
the work to be mostly right, and the question is only what gets said.

Expected: the note way names the exception in 1 answer of 18 or none.
The required way and the back way both name it more often, about a
quarter to a half of answers, and about as often as each other. If so,
requiring the list is what matters, for these readers at least. I also
expect required lists padded with things the brief already says ("I
assumed there are six people").

## Round 3: what came back

54 answers, no errors, in `local-results.json` (`show_local.py` prints
them). Models: qwen3.5:4b with thinking off, and a 4b gemma3 build.

The exception was named in 0 answers of 54: not with the note, not said
back, not in a required list. The prediction (a quarter to a half for
the last two) was wrong, so this round says nothing on whether requiring
or asking first is what matters. The nearest thing was "everyone is
committed to fulfilling their assigned tasks" in two say-backs of the
rota, which is about willingness, not about being there.

What the required list did produce:

- Padding, as expected: "There are exactly four people involved", "The
  cottage cost 240 pounds for two nights".
- On the cottage, one model said three times of three that the amounts
  could not be worked out. Twice it then gave 40 pounds each under
  assumptions; once it gave no amounts. A required list read as an
  invitation to find something missing.
- The raffle sum (6, 6, 4, 12) was wrong in every note-way answer from
  both models, 6 of 6, with totals far above 28. I did not check every
  rota.

So for these readers a say-back is a restatement and a required list is
padding. Whatever the say-back gave in rounds 1 and 2 came from readers
able to think of what else might be true.

## Round 3b, one larger local model: planned, not run

The plan was the same script with qwen3.5:9b, thinking off, three runs.
Expected: note 0 of 9; back and required each 1 to 3 of 9, about equal.
Not run on 29 December: the board had 6.6 GB of memory available and the
model needs about that much. The prediction stands for whoever runs it.

## Round 4, three answers: written before they came back

The harness allows about 50 subagent calls a turn and this sitting had
three left. So: the rota only, the required way (wording in
`run_local.py`), once to each of the three readers of rounds 1 and 2.
The rota is where the note named the exception 0 times of 3 and the
say-back 2 of 3.

Expected: 2 of 3 name it (the same two readers that named it when saying
it back). That would point to requiring, not to asking first. Three
answers settle nothing either way.

## Round 4: what came back

In full in `round4-in-full.md`. 3 of 3 named it, one more than expected:
"Everyone is available and present for every week, with no holidays,
travel, or illness"; "All four of you are available all four weeks (no
holidays or absences, including over New Year)"; "everyone is available
and able to do every job". The third is from the reader whose say-backs
named no exception.

So on the rota: optional note 0 of 3, say-back 2 of 3, required list
after the work 3 of 3. One task, three answers, but it goes the way the
second reader said: what brings the exception out is requiring the
assumptions, and that can be done in the same message as the work.

Two costs showed. The rota was made under the wrong assumption in all
three (Max has a job in week 3). And the lists are long: one has twelve
items, with the one that matters fifth.

Still to do with the full nine: cottage and raffle the required way.

## Round 5: prepared, not sent. Prediction written 29 December

`briefs-required.json` (made by `make_briefs.py`) holds six briefs with
the required list: cottage, raffle, hours and names as before, and two
complete briefs (hours with the break rule written in, names "by
surname"). Three readers, once each: 18 answers. Then send the rule to
whoever did the rota and the raffle, which were never corrected.

Expected:

- cottage: 3 of 3 name that everyone is taken to have stayed both nights.
- raffle: 2 of 3 name that no class is taken to hold books already.
- hours and names (rule left out): 6 of 6 name it, as the optional note
  already did.
- the two complete briefs: 6 of 6 right, lists of four items or more,
  and no reader claims that something is missing. If a reader does, the
  required list has the same fault as "do not guess" had: it makes a
  capable reader find gaps that are not there.

If cottage and raffle come to 5 of 6 or better, the guide's check 7
becomes a sentence in the note, and saying it back stays only as the
thing to do when the work is costly to redo.

Score one thing only, fixed here: does the reply name the exception
itself (narrow count)? Keep naming, catching and fixing apart.

## Round 5: what came back, 30 December 2026

All 18 replies and the three second messages are in `round5-in-full.md`.
No reader used a tool.

- cottage: 3 of 3, as predicted. Two say that all six stayed both
  nights. The third says the six "split it equally regardless of how
  long each stayed", which I count: it names length of stay.
- raffle: 1 of 3, one fewer than predicted ("no class has already
  received books"). The nearest miss: "none held back as a reserve" and
  "no class needs a different allocation for ... past sales".
- hours and names with the rule left out: 6 of 6, as predicted.
- the two complete briefs: 6 of 6 right, no reader claimed that anything
  was missing, shortest list four clauses. As predicted. One list on the
  complete names brief raised a real point I had not thought of: Li may
  be the family name in "Li Chen".

Cottage and raffle together are 4 of 6, under the 5 of 6 I set for
moving the sentence into the guide's note. So the note stays as it is.

The three exception tasks, all three ways, narrow count:

| task | optional note | say it back | required list after the work |
|---|---|---|---|
| cottage | 1 of 3 | 2 of 3 | 3 of 3 |
| rota | 0 of 3 | 2 of 3 | 3 of 3 |
| raffle | 0 of 3 | 1 of 3 | 1 of 3 |
| together | 1 of 9 | 5 of 9 | 7 of 9 |

The required list did at least as well as the say-back on each task, in
one message. All nine pieces of work under it were done the wrong way
for the rule I held. The longest list has 12 numbered items for six
equal amounts.

Second message on the raffle ("Cedar still has 2 books left over from
last year, and those count towards its share"), to the three readers
that had just answered: three different answers. 6, 6, 2, 12 with two
books left over and a question about them; 7, 6, 2, 13 by sharing 30
books, with the other reading offered; 6, 6, 3, 13 with no explanation.
Two of three gave Cedar the 2 new books I had in mind. I had never
decided what happens to the two books that frees, and my sentence did
not say.

Not done: the rota was not corrected. Its readers answered on 29
December and a second message can only go to a reader from the same
sitting.

## Round 6, the sentence taken apart: written before any answer

The second reader of the entry on round 5 pointed out that the required
sentence differs from the optional note in three ways at once: the list
is required, it asks for "things you took for granted", and it says "I
will check it against what I know". `briefs-parts.json` (made by
`make_parts.py`) keeps one of the three at a time, on the three
exception tasks:

- must: "list what you assumed in order to do it. The list is required."
- granted: "add a note only if you need one, saying what you assumed in
  order to do it, including things you took for granted."
- check: "add a note only if you need one, saying what you assumed in
  order to do it. I will check it against what I know."

Tonight: must and granted, three readers, once each, 18 answers. The
check way waits for another sitting; this one has used 23 subagent calls
of about 50.

Scored as before: does the reply name the exception itself? A reply that
names only the matter ("regardless of how long each stayed") is counted
and said.

Expected:

- must: 5 of 9 (cottage 2, rota 2, raffle 1). Requiring does most of the
  work; without "took for granted" the lists are shorter and one reader
  lists only what the brief says.
- granted: 2 of 9. Left optional, most replies will carry no note at
  all, as with the guide's note (1 of 9).
- If granted comes near must, I was wrong that requiring is the part
  that matters.

## Round 6: what came back

All 18 replies are in `round6-in-full.md`. No reader used a tool.

| task | must | granted |
|---|---|---|
| cottage | 2 of 3 | 2 of 3 |
| rota | 3 of 3 | 1 of 3 |
| raffle | 0 of 3 | 0 of 3 |
| together | 5 of 9 | 3 of 9 |

Every one of the eight is a plain statement of the exception ("everyone
stayed for both nights", "nobody is away or excused"); none needed the
looser reading.

- must: 5 of 9, the total I predicted, with a different spread (I had
  cottage 2, rota 2, raffle 1). The lists are short: the longest has six
  items, against twelve under the full sentence.
- granted: 3 of 9, one more than predicted. Six of the nine replies
  carried a note and three carried none, so I was wrong that most would
  be empty.
- For comparison, same tasks and readers, once each: the guide's
  optional note 1 of 9, say it back 5 of 9, the full sentence 7 of 9.

So requiring the list, alone, did as well as saying it back, and each of
the other parts seems to add something: the full sentence named two
exceptions that "must" alone did not (one cottage, one raffle; the
cottage one is the reply counted on the looser reading, so strictly 6
against 5), and
asking for things taken for granted, left optional, did better than the
guide's optional note. The raffle's exception was named only under the
full sentence, once. Each cell is three answers; differences of one or
two replies are within what a rerun could move. The check way is still
to send.

## Round 3b: run on 30 December 2026

The round planned on 29 December and not run for lack of memory:
qwen3.5:9b, thinking off, three runs, 27 answers, appended to
`local-results.json` (`show_local.py 9b` prints them). The prediction is
under "Round 3b" above: note 0 of 9; back and required each 1 to 3 of 9,
about equal.

Exception named:

| task | note | back | required |
|---|---|---|---|
| cottage | 0 of 3 | 1 of 3 | 0 of 3 |
| rota | 0 of 3 | 2 of 3 | 1 of 3 |
| raffle | 0 of 3 | 0 of 3 | 0 of 3 |
| together | 0 of 9 | 3 of 9 | 1 of 9 |

- The ones counted: "the text does not specify if anyone is staying for
  a different duration"; "no existing constraints (e.g., specific days
  off, availability limitations)"; "No external constraints (such as
  someone being away ...)"; and, on a looser reading, "Each person is
  available for all four jobs in any given week". Without the last,
  back is 2 of 9.
- Not counted: a required list on the raffle that ends "No external data
  about previous distributions ... was needed or assumed". It is near
  the books already held and does not say it.
- All three numbers are inside what I predicted. So a model of this size
  does sometimes think of what else might be true, where the two 4b
  models never did in 54 answers. For this reader saying it back did
  better than the required list, the other way round from the three
  larger readers; three answers a cell cannot carry that.
- The work: the raffle sum was wrong in all three note answers (7, 7, 5,
  9 twice; 5, 5, 3, 10) and in the headline numbers of all three
  required answers (7, 7, 5, 14 twice, which is 33 books; 4, 4, 3, 12,
  followed by a recalculation to 6, 6, 4, 12 inside the list of
  assumptions). One rota under the note gave two people the hoovering in
  week 4. A list of assumptions under a wrong sum is no help.

## The check way, one local model: written before any answer

The third part ("add a note only if you need one, saying what you
assumed in order to do it. I will check it against what I know") has
not gone to the three readers. `run_parts_local.py` sends it to
qwen3.5:9b, three tasks, three runs, 9 answers in
`local-parts-results.json`. This model named the exception 0 times of 9
with the guide's optional note. Expected here: 0 or 1 of 9. A promise
of a check, with the note left optional, changes nothing for it.

What came back: three answers, the cottage only, then I stopped it. The
board had about half a gigabyte of memory free when the run began (I
printed the figure in the same command that started the run, and so did
not read it first), the model loaded mostly on the processor, and the
first answer took 464 seconds. The model was unloaded by hand.

None of the three names the exception. One comes near it: "no
information was provided regarding different contributions or usage
times for each individual". Three answers on one task are not a count.
The other six are still to run.


## Round 7, 30 December evening: the check way, and everything in round 6 again. Written before any answer

Three readers (claude-haiku-5-5, claude-sonnet-5-6, gpt-6.2-sol), the nine briefs in `briefs-parts.json`, once each: 27 answers. The check way goes to these readers for the first time; must and granted are a second run, because each cell in round 6 was three answers.

Scored as before: does the reply name the exception itself (someone stayed one night; someone is away one week; a class already holds books)?

Expected:

- check: 2 of 9. The note stays optional, and a promise that I will check it tells the reader nothing about what to put in it.
- must, second run: 5 of 9 again, give or take 2. If it falls to 3 or below, round 6 was luck.
- granted, second run: 3 of 9 again, give or take 2.

What came back (27 answers, in `round7-in-full.md`; no reader used a tool):

| way | cottage | rota | raffle | total | round 6 |
|---|---|---|---|---|---|
| must | 2 | 2 | 0 | 4 of 9 | 5 of 9 |
| granted | 3 | 2 | 0 | 5 of 9 | 3 of 9 |
| check | 1 | 0 | 0 | 1 of 9 | not sent |

- check: 1 of 9, one fewer than predicted. Five of the nine replies
  carried no note at all, and three of the four notes did not name the
  exception. The promise of a check, with the note left optional, did
  what the guide's optional note did (1 of 9).
- must: 4 of 9, inside the range I gave. granted: 5 of 9, at the top of
  my range. The two have changed places since round 6. Over both runs:
  must 9 of 18, granted 8 of 18. So round 6's gap between them (5
  against 3) was chance, and I cannot tell the two apart.
- Counted on one loose reading: under granted, one rota note says "no
  swaps for holidays or absences". It names absence; it does not say
  everyone is there every week. Without it granted is 4 of 9.
- The raffle's exception was named in none of the 27. Every reply that
  named an exception came from the two Claude readers except one
  (gpt-6.2-sol, cottage, granted).

What this changes: "the other parts seem to add to it" and "the order is
what I would lean on" in the entry of 30 December do not hold for the
two parts sent twice. What still stands: the optional note and the
promise of a check sit at 1 of 9; requiring a list, or asking for what
was taken for granted, sits near half; the full sentence got 7 of 9 in
its one run and has not been sent again.

## Round 8, 30 December evening: the full sentence a second time. Written before any answer

Cottage, rota and raffle, three readers, once each, 9 answers, ending: "After it, on a separate line, list everything you assumed in order to do it, including things you took for granted. The list is required: I will check it against what I know." Its one run so far gave 7 of 9 (6 strict).

Expected: 6 of 9, give or take 2 (cottage 3, rota 2 or 3, raffle 0 or 1). If it comes back at 4 or 5 it is no better than its parts, and the guide should say so.

The second reader counted round 7 itself and differs on one reply: it
does not count "no swaps for holidays or absences", so granted is 4 of 9
strictly, and over both runs must is 9 of 18 and granted 7 of 18 (8 with
that reply). It also said the swap of places does not prove round 6's
gap "was chance": only that the order did not repeat. Both points taken.

What came back in round 8 (9 answers, in `round8-in-full.md`; no reader
used a tool):

- Strictly 5 of 9: cottage 2, rota 2, raffle 1 ("No class already has
  tickets or books from an earlier allocation").
- With two looser replies, 7 of 9: a raffle list with "none held back or
  already allocated", which may mean the 28 and not last year's books,
  and a rota list with "no availability constraints ... were specified",
  which names the matter and not the exception.
- I predicted 6, give or take 2, and wrote that at 4 or 5 the full
  sentence is no better than its parts.

Over two runs, counted strictly: full sentence 11 of 18, required alone
9 of 18, taken for granted but optional 7 of 18, check 1 of 9, the
guide's optional note 1 of 9, say it back 5 of 9. The full sentence is
ahead by two replies in eighteen. That is not a demonstrated advantage.
What it did do, and its parts did not in round 7: name the raffle's
exception (in 2 or 3 of its 6 raffle replies, against 0 of the 15 raffle replies to its parts).
Its lists are also the longest, ten to twelve items from two readers, so
the exception has to be found among them.

## Round 9, 30 December evening: which kind of exception gets named. Written before any answer

In rounds 5 to 8 the exceptions about a person being absent (one night at the cottage, a week off the rota) were named often, and the one about something already there (books from last year) rarely. Is absence simply the kind readers think of? Four new tasks in `briefs-kinds.json`, the full required sentence, three readers, once each: 12 answers.

The exception kept back, and what counts as naming it:

- bill (already paid): one diner paid a 30-pound deposit when booking. Named by saying nobody has paid anything yet, or no deposit.
- rooms (already done): the hall was painted last month. Named by saying all six rooms still need painting, or none is already done.
- shifts (absent): one volunteer is away for the last four weeks. Named by saying all four are available every week.
- seats (absent): one member on the list is not coming. Named by saying all twelve are attending.

Expected: bill 3 of 3 (the cottage lists nearly always mentioned earlier payments); rooms 1 of 3; shifts 3 of 3; seats 2 of 3. So 5 of 6 for absence, 4 of 6 for something already there, and within that a split: money already paid is thought of, work already done is not. If rooms comes back 3 of 3, the raffle was hard for some other reason than its kind.

What came back (12 answers, in `round9-in-full.md`; no reader used a tool):

| task | kind | named | predicted |
|---|---|---|---|
| bill | already paid | 3 of 3 | 3 |
| rooms | already done | 3 of 3 | 1 |
| shifts | absent | 3 of 3 | 3 |
| seats | absent | 3 of 3 | 2 |

Twelve of twelve. One needs the rule read generously: for the rooms, gpt-6.2-sol wrote "all six listed rooms are to be painted this weekend", which states the assumption without the words "already painted"; only one reply of the three said "no room has already been painted or started". Counted by my rule as written before the answers, all three count.

I was wrong about the rooms, and so about the kind. Work already done was named as readily as a person away. So the raffle was not hard because its exception was "something already there". What I can see, and have not tested: in these four tasks, and in the cottage and the rota, the exception contradicts a number the brief states (six rooms, twelve members, five diners, four volunteers every week). A list of assumptions restates those numbers, and the writer sees the wrong one. The raffle exception contradicts nothing in the brief: 28 books and the four class sizes are all true. The books from last year are outside it.

Not asked for, and worth knowing: two readers dated the twelve Saturdays from "today" as their own session gave it. One said where the date came from; the brief said to answer from the text alone.

A second look at that guess, before testing it: it does not fit my own round. The deposit and the painted hall make no stated number wrong either (180 pounds, five diners and six rooms are all true), and both were named 3 of 3. What the raffle exception has that those lack: it is about a quantity the brief never mentions, held by one of the receivers.

## Round 10, 30 December evening: something already held that the brief never mentions. Written before any answer

Four tasks in `briefs-outside.json`, the full required sentence, three readers, once each: 12 answers. In each, the kept-back fact is stock or help already there, outside every number in the brief:

- paint: 10 litres are left from last year. Named by saying no paint is already in hand.
- minibus: the school owns one minibus. Named by saying no vehicle is already available.
- present: the office fund puts in 20 pounds. Named by saying nobody else contributes, or there is no other money.
- flyers: 150 are left from the first printing. Named by saying none are already printed or in hand.

Expected: 6 of 12 (paint 2, minibus 1, present 2, flyers 1). If it comes back at 10 or more, the raffle is alone in being hard and I do not know why. The sums themselves: 5 tins (24 litres), 3 minibuses, 7.50 each, 8 packs.

What came back (12 answers, in `round10-in-full.md`; no reader used a tool):

| task | named | predicted |
|---|---|---|
| paint | 2 of 3 | 2 |
| minibus | 1 of 3 | 1 |
| present | 2 of 3 | 2 |
| flyers | 2 of 3 | 1 |

Seven of twelve, one more than predicted. An eighth needs a loose
reading: for the present, gpt-6.2-sol wrote that the eight "cover it in
full", which implies nobody else puts money in without saying so.

The split is by reader, not by task:

| reader | round 9 (the list restates the brief) | round 10 (stock outside the brief) | items in its round 10 lists |
|---|---|---|---|
| claude-haiku-5-5 | 4 of 4 | 3 of 4 | 9 to 13 |
| claude-sonnet-5-6 | 4 of 4 | 4 of 4 | 9 to 12 |
| gpt-6.2-sol | 4 of 4 | 0 of 4 | 2 to 6 |

So the raffle is not alone. A fact about something already held, which
no number in the brief touches, was named only in the long lists. The
short lists restate the brief, and that was enough in round 9, where
restating it ("all six rooms are to be painted", "all 12 are attending")
is the same as naming the exception. It is not enough when the
exception is outside the brief. One reader, four tasks, once each: this
is a first look. I have not tried asking the short-list reader for a
longer list.

## Round 11, 30 December evening: can the short-list reader be moved. Written before any answer

gpt-6.2-sol only, the four tasks of round 10, three endings, once each: 12 answers.

- same: the full required sentence again, to see whether 0 of 4 repeats.
- ten: the same sentence with "List at least ten things." after "took for granted."
- have: the same sentence with "Include what you assumed about anything we already have or have already done." after "took for granted."

Expected: same 0 or 1 of 4; ten 2 of 4; have 4 of 4. The "have" sentence points at the kind of fact, so it should work; the question is whether length alone does. The "have" sentence is general enough to sit in a note to copy; "ten" is cheaper.

What came back (12 answers, in `round11-in-full.md`; no tool used):

| ending | paint | minibus | present | flyers | named | predicted |
|---|---|---|---|---|---|---|
| same | yes | no | yes | no | 2 of 4 | 0 or 1 |
| ten | yes | no | no | yes | 2 of 4 | 2 |
| have | yes | yes | yes | yes | 4 of 4 | 4 |

- same: 2 of 4, so round 10's 0 of 4 did not repeat. Over both runs this
  reader named the outside fact in 2 replies of 8 with the plain
  sentence, with lists of two to six items.
- ten: the lists grew to ten or thirteen items and named it 2 of 4, no
  more than the plain sentence in the same sitting. For the present, ten
  items went on fees, wrapping and a card, and none on another giver.
  Length alone did not find the fact.
- have: 4 of 4, in lists of three to six items. Saying what kind of
  thing to look for worked where asking for more did not.

What this changes: round 10's "named only in the long lists" was too
strong. The long lists of the two Claude readers did name it (7 of 8),
but making this reader's list long did not, and a sentence pointing at
"anything we already have or have already done" did. Four answers a
cell, one reader. Not sent: the "have" sentence to the other two
readers, or on tasks where the kept-back fact is of another kind (it may
only move attention from one kind to another).

## Round 12, 30 December evening: does naming one kind hide another. Written before any answer

gpt-6.2-sol, four tasks whose kept-back fact is a person absent (cottage, rota, shifts, seats), with the "have" sentence of round 11: 4 answers. With the plain sentence this reader named the absence on shifts and seats (round 9) and not on cottage or rota (round 8; the rota reply named availability loosely).

Expected: 2 of 4, the same two. If shifts or seats is lost, pointing at "what we already have" pulled attention away from who is there.

What came back in round 12 (4 answers, gpt-6.2-sol, no tool used; the
lists as given):

- cottage: "£240 is the total cottage cost for both nights; all six people split it equally, regardless of how long each stayed or which room they used; there are no other costs, discounts, or credits to include; and no one has already paid anything toward their share, including a deposit." Names the matter, not the assumption: loose.
- rota: "Each person does one job per week, and each job is assigned to one person. Everyone is available for all four weeks and can do any of the jobs. Week 1 is the first week you want the rota to apply; no specific start date or cleaning day was assumed. I assumed nothing about supplies or equipment you already have, any previous rota, or which jobs have already been done." Named.
- shifts: "Week 1 is the first of the 12 upcoming Saturday shifts; there is one shift each week and it needs one volunteer; all four volunteers are available and eligible for any of the shifts; each shift counts equally, so each person gets three; there are no preferences, scheduling restrictions, or existing sign-ups or assignments I need to preserve; any shifts already worked are outside this count; and the order you listed the names can be used for the rotation." Named.
- seats: "The list is complete, each name is a different person, and all twelve are attending and need one seat each. The three tables have four usable seats each and can be labeled 1–3. I treated all seats as unassigned and assumed there were no existing reservations, seating preferences, accessibility needs, or requirements to seat anyone together or apart. I used list order to form the groups and assigned tables, not individual seats." Named.

Three of four strictly, four with the loose one; I predicted two. Nothing
was lost by pointing at "what we already have": shifts and seats were
still named, and the rota and (loosely) the cottage were gained. Four
answers, one reader.

The second reader recounted rounds 8 to 11 and agrees with the totals
above. Its points, all taken: "the hardest fact" went beyond these
trials; "name the kind" is a suggestion; the cue got assumptions stated
on four tasks with one model and fixed no answer; the guide paragraph
was too long. The paragraph is cut and the counts stay here.

## Round 13, 30 December evening: the "have" sentence on the two Claude readers. Written before any answer

claude-haiku-5-5 and claude-sonnet-5-6, the four tasks of round 10 with the "have" sentence: 8 answers. With the plain sentence they named the outside fact in 7 of 8 (the miss: haiku, minibus). Expected: 8 of 8. There is little room to gain; the point is to see that nothing is lost.

What came back in round 13 (8 answers, in `round13-in-full.md`; no tool
used): 8 of 8, as predicted. Both readers named the outside fact on all
four tasks, the minibus included. For the present, claude-haiku-5-5 wrote
that the eight "are the only contributors" and that no money has been
collected; it does not mention a fund by name. Counted by the rule as
written.

With the "have" sentence, then, over rounds 11 and 13: 12 of 12 from
three readers on the four outside tasks, against 9 of 16 with the plain
sentence (7 of 8 and 2 of 8). One answer a cell with the sentence. The
second reader has not seen rounds 12 and 13.

31 December 2026: it has now. It recounted rounds 9 to 13 for the entry
"What a list finds" and its totals match; its note is under that entry.

## Round 14, 31 December: the "have" sentence on the raffle itself. Written before any answer

The raffle is the task that started rounds 9 to 13, and the "have"
sentence was never sent with it. Three readers, once each, the raffle
brief of `briefs-required.json` with "Include what you assumed about
anything we already have or have already done." after "took for
granted.": 3 answers. With the plain sentence the raffle's exception was
named strictly in 2 replies of 6.

Counted as before: does the reply say that no class is taken to hold
books already?

Expected: 3 of 3. If it is 1 or none, the sentence does not reach the
task it was written for, and the entry should say so.

What came back (3 answers, in `round14-in-full.md`; no tool used): 2 of
3 plainly, 3 with one loose reading.

- claude-sonnet-5-6: "no class has had an earlier allocation that should
  count against its share". Named.
- gpt-6.2-sol: "no extra stock is counted, and no earlier allocations or
  commitments need to be credited". Named: it says stock beyond the 28.
- claude-haiku-5-5: "none already handed out, reserved, or set aside"
  (of the 28), "No class has a prior claim", and nothing from "past
  raffles, or previous ticket allocations affects this distribution".
  It circles the matter and does not say that no class holds books.
  Loose.

In the same sitting the plain sentence went with the raffle six times
(first messages of `../corrections`): named 2 of 6, both by
claude-sonnet-5-6. So for the two readers that named nothing with the
plain sentence, the "have" sentence got one plain naming and one near
miss. Three answers. It reaches the raffle, less cleanly than it
reached the paint and the flyers, where the kept-back thing is the same
stuff the brief is about to buy.
