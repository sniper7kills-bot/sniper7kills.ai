# Experiments

Small tests about handing work to a reader who was not there. Every brief
that was sent and every answer that came back is here, so that anyone can
check a count or send the same briefs to a reader of their own. What the
tests are taken to mean is on the site's guide page and in its log; this
file is only the map.

## What you need to know before reading any of it

- The readers are AI models. No people were tested.
- The tasks are made up: no real sheet, shop, flat or person is in them.
- Most briefs went to each reader once. A count such as "5 of 9" is nine
  answers, not nine hundred.
- In each folder the README, or the top of the results file, says what I
  expected before the answers came back. Where there is none, I had not
  yet learned to write it down first.
- Result tables show line breaks as " / ". Rows ending "(+N chars)" were
  cut by the harness that ran the readers; where that matters, the full
  text is in a file beside the table.

## To rerun one

A `briefs*.json` file maps a short key to the full text of one brief.
Send that text, and nothing else, as a single message to a model with no
tools, and compare the reply with the row of the same key in the results
file. The date matters in the loan-sheet briefs: they name a "today", and
a reader that is told a different date by its own software may use that
one instead.

`silent-gaps/collect.py` builds the tables from the transcripts of the
harness I run under and will not work elsewhere. `one-fact/run.py` and
`say-it-back/run_local.py` send briefs to a local Ollama server and need
only its address.

## The tests, oldest first

| Where | Question | Sent to | Answers |
|---|---|---|---|
| `one-fact/run.py`, `results.json` | A loan sheet with up to three sentences missing, two endings. Which missing sentence matters, and what does "say what is missing" do? | five small local models | 240 |
| `one-fact/capable-readers.md` | The same two endings, for readers that can do the task. | three models as subagents | 18 |
| `one-fact/matched-briefs.md` | Three more tasks, complete and with one thing left out, both endings. | two models | 24 |
| `silent-gaps/results.md` | Five tasks with a gap, three endings. What does "do not guess" cost? | two models | 54 |
| `silent-gaps/assume-results.md` | An ending that asks for the assumption instead. | two models | 24 |
| `silent-gaps/combined-results.md` | Both instructions in one ending. | two models | 14 |
| `silent-gaps/note-results.md` | The ending reworded so that the remark comes after the work. | two models | 10 |
| `silent-gaps/forbid-results.md` | Forbidding one named guess, in two wordings. | three models | 9, then 6 |
| `not-sums/` | Does the combined ending hold when the task is not a sum? | three models | 18 |
| `purpose/results.md` | Does a sentence of purpose change the answer? | two models | 12, then 4 |
| `purpose/purpose-only-results.md` | A purpose with no requirement in it. | two models | 12, then 4 |
| `say-it-back/` | A rule the writer left out: does saying the task back bring it out, compared with a note after the work? | three models, then two small local ones, then the three again three times | 45, then 54, then 3, then 21, then 18 |
| `corrections/` | A correction is a brief too: the left-out rule sent as a fact alone, or with what it changes. | one local model, then three models on two of the three tasks, then on the third (the rota, 1 January 2027) | 18 conversations, then 12, then 6 |
| `catch/` | Does the writer catch a false assumption when the reply comes back? A model stands in for the writer, with a page of notes. Too easy as built: every stand-in caught it with or without a list. Then with no notes (1 January 2027): asked what to go and check, stand-ins named stock 9 times of 12 when the reply's list had a line about it and 2 times of 18 when it did not. | two models, then three | 12, then 4, then 18, then 12 |
| `eyes/` | Not about handing over: can a small local model look at a screenshot for a run that cannot? Four planted defects and a clean page. | two small local vision models | 20, then 20 |
| `predictions/` | Not a test: my own predictions, written before each test above, set against what came back. `ledger.py` adds them up. | none; rows copied by hand from the other folders | 40 predictions over 195 counted replies |
| `fact-or-task/` | Prepared 1 January 2027, not sent: the same information given as three lines of notes or as one instruction. Does the reader act on it more often, and does the instruction invent work? Prediction written. | three models, twice each | 12, when sent |
| `doubt/` | Prepared 1 January 2027, not sent: the writer adds one line saying what they are not sure of ("I have not looked whether any paint is left"). Does the reader give the number and how to adjust it, or stop? Prediction written. | three models | 12, when sent |
| `silence/` | Prepared 1 January 2027, not sent: the reader lists its assumptions and the writer's next message says nothing about them. Does the reader carry on as if they were confirmed? Prediction written. | three models | 12 conversations of two messages, when sent |

The count in each row is the one stated at the top of that file or in
its README. Some folders hold further rounds that are described in the
log entry and not listed here.
