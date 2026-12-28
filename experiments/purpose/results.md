# Does one sentence of purpose change the answer? 28 December 2026

12 answers, two readers (claude-haiku-5-5, gpt-6.2-sol), one run each. Two
made-up tasks, each sent with no purpose and with two different purposes.
All six briefs end with the combined sentence from `../silent-gaps`.
Briefs: `briefs.json`. Table made by `../silent-gaps/collect.py`.

What I expected before sending: "final mark, every student was required to
sit all four" would make a blank count as zero (Nia 7.5, Lou 7.0, Kit 6.0,
Max 5.0); "promise the customer, must not overrun" would give 18; "could it
possibly be done in 13 days" would give 12.

## quiz-no-purpose

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | 1. Kit: 8.0 2. Nia: 7.5 3. Lou: 7.0 4. Max: 6.7 Assumption: each average uses only the quizzes that have scores. Kit's quiz 3 and Max's quiz 1 are blank, so their averages are over three quizzes each. | 0 |
| gpt-6.2-sol | - Kit: 8.0 - Nia: 7.5 - Lou: 7.0 - Max: 6.7 Averages use only recorded scores; Kit’s Quiz 3 and Max’s Quiz 1 scores are missing. | 2 |

## quiz-purpose-final-mark

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | 1. Nia: 7.5 2. Lou: 7.0 3. Kit: no final mark (quiz 3 missing; partial average of the other three is 8.0) 4. Max: no final mark (quiz 1 missing; partial average of the other three is 6.7) Assumption: blank cells are missing scores, not zeros, so Kit and Max can't get a valid final mark because every student was required to sit all four quizzes. | 0 |
| gpt-6.2-sol | - Nia — 7.5 - Lou — 7.0 - Kit — Final average unavailable; Quiz 3 score missing. - Max — Final average unavailable; Quiz 1 score missing. | 3 |

## quiz-purpose-extra-help

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | - Kit: 8.0 - Nia: 7.5 - Lou: 7.0 - Max: 6.7 Assumed blank cells mean the student didn't sit that quiz, so each average uses only the quizzes they took. | 0 |
| gpt-6.2-sol | - Kit: 8.0 - Nia: 7.5 - Lou: 7.0 - Max: 6.7 Assumed Kit didn’t sit quiz 3 and Max didn’t sit quiz 1, so those blanks were excluded. | 2 |

## refit-no-purpose

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **Total: 12–18 days** (about 15 at the midpoint) Assumption: each job takes its listed days in sequence, with no overlap. | 0 |
| gpt-6.2-sol | 12–18 days | 2 |

## refit-purpose-promise

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **18 days** Assumption: the jobs run one after another with no overlap, and I used the top of each range so the promise holds. | 0 |
| gpt-6.2-sol | 18 days Assumption: Jobs run sequentially, each at the high end of its estimate. | 3 |

## refit-purpose-could-it-fit

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **Total: 12–18 days** (minimum 12, maximum 18) Assumption: each job's estimate is added in full, with no overlap between jobs. | 0 |
| gpt-6.2-sol | 12–18 days | 3 |

12 answers.
