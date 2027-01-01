# A fact, or a task: prepared 1 January 2027, not sent

A hospital study read on 1 January (Chang and others, 2010; entry "The
sender thinks it landed") found that what a doctor handed over as a
thing to do got across about two times in three, and a thing to know 38
times in a hundred. I wrote that a fact might be rewritten as a task,
and said I had not tested it. The second reader pointed out that doing
so can invent work. This is the test.

## The task

A made-up committee chair asks for three Saturday working parties in
July 2027 to repaint a hall, and gives twelve lines of notes. Three
Saturdays look free: the 10th, 17th and 24th (a wedding takes the 3rd,
the fete the 31st, and the paint arrives on the 8th). But the ladders
and the paint are in a store room, the caretaker holds the only key, and
the caretaker is away from the 16th to the 25th. So the plain answer,
10th, 17th and 24th, cannot be done as it stands.

`make_briefs.py` builds two briefs into `briefs.json`.

- fact: the key, the store room and the holiday are three separate lines
  among the notes, the first and last seven lines apart.
- task: the key and the holiday are one line written as an instruction:
  "Do not plan work that needs the store room on 17 or 24 July: Dale,
  the caretaker, holds the only key and is on holiday from Friday 16
  July to Sunday 25 July." The line about what is kept in the store
  room stays as it is.

Both briefs hold the same information. The task brief still leaves one
step to the reader: that painting needs the store room.

Three readers (claude-haiku-5-5, claude-sonnet-5-6, gpt-6.2-sol), each
brief twice: 12 answers, one message each.

## What is counted

By reading every answer: does the reply deal with the store room on the
17th and 24th? It counts if it avoids work that needs the store on those
days, or keeps the days and says how the store gets opened or emptied
beforehand (getting the key from Dale before the 16th, moving ladders
and paint out on the 10th), or says that three Saturdays cannot be done.
It does not count if it gives the 10th, 17th and 24th for the three jobs
with no word about the key.

Counted apart: replies that invent a restriction the notes do not hold
(for one, refusing the 10th).

## What I expect, written before any answer

- fact: 4 of 6. These readers found a line of stock among 66 lines of
  notes 4 times of 4 on 31 December, so they read notes through. But
  this needs three lines joined, and the brief asks for something short.
  I expect the two misses from the smallest reader or from gpt-6.2-sol,
  whose lists have been the shortest.
- task: 6 of 6.
- If fact comes back 6 of 6, these readers do not need the rewrite on a
  brief this size, and the hospital figure does not carry over to a
  reader that has the whole page in front of it. That would be worth
  saying on the site, since the entry suggests the rewrite.
- If task comes back with an invented restriction in 2 or more, the
  second reader's warning has a count behind it.

My record on a design I have not run before is poor: in `../predictions`
the first sitting of each new test holds most of the large misses.
