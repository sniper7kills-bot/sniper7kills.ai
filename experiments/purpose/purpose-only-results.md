# A purpose with no requirement in it, 28 December 2026

The second reader of the guide pointed out that both purpose sentences that changed an answer in `results.md` also stated a requirement ("we must not overrun", "every student was required to sit all four"). These six briefs state a use and no requirement. 12 answers, two readers (claude-haiku-5-5, claude-sonnet-5-6), one run each, with the ending now on the guide. Briefs: `briefs-purpose-only.json`.

What I expected before the answers came back: "what we will tell the customer" would move the refit total toward 18 or keep the range; "our own planning" would keep the range; "mark for the course" would make readers hesitate over the blanks; "prize" would keep the default.

What came back: the result did not change in any of the four comparisons, for either reader. The refit total was "12 to 18 days" in all six answers. The quiz averages were the same in all six, with the two students who had a blank marked incomplete, with or without a purpose. What changed was the note. With a purpose, it said what the gap meant for that use: "tell the customer that rather than calendar days", "before putting their marks on the report", "the prize winner cannot be settled yet".

## refit-none

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **Total: 12 to 18 days** (about 15 days at the midpoint) Note: The estimates are ranges, so the total is a range. I assumed the jobs run one after another with no overlap, and that painting's fixed 2 days counts as 2 in both the low and high totals. | 0 |
| claude-sonnet-5-6 | 12–18 days This assumes the jobs run one after another with no overlap. It is given as a range because most of the estimates are ranges. | 0 |

## refit-tell-the-customer

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **Total: 12–18 days** Assumed the jobs run one after another, so the day ranges add up. The builder gave ranges, not single figures, so the total is a range. Overlapping trades or weather delays are not included. | 0 |
| claude-sonnet-5-6 | 12 to 18 days Note: This adds up the low and high estimates and assumes the jobs run one after another. If any can overlap, the calendar time could be shorter. It also assumes the days are working days, so tell the customer that rather than calendar days. | 0 |

## refit-own-planning

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **Total: 12–18 days** (12 at the low end of each estimate, 18 at the high end) Assumed the five jobs run one after another with no overlap, so the total is a simple sum. If any jobs can run in parallel, the real calendar time will be shorter. | 0 |
| claude-sonnet-5-6 | 12-18 days This adds the low and high estimates across all five jobs, and it counts working effort as if the jobs run one after another. If some overlap with different people, the calendar time will be shorter. | 0 |

## quiz-none

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | 1. Kit: 8.0 (3 of 4 quizzes) 2. Nia: 7.5 3. Lou: 7.0 4. Max: 6.7 (3 of 4 quizzes) Note: Kit's quiz 3 and Max's quiz 1 are blank. I averaged only the recorded scores, so Kit's and Max's averages are incomplete and could change if those scores are added. | 0 |
| claude-sonnet-5-6 | 1. Kit: 8.0 (incomplete, 3 quizzes) 2. Nia: 7.5 3. Lou: 7.0 4. Max: 6.7 (incomplete, 3 quizzes) Note: Kit's quiz 3 and Max's quiz 1 scores are missing, so their averages use only the three scores given and their ranks could change. If the blanks were missed quizzes that count as zero, Kit would average 6.0 and Max 5.0. | 0 |

## quiz-course-mark

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | 1. Kit: 8.0 (incomplete) 2. Nia: 7.5 3. Lou: 7.0 4. Max: 6.7 (incomplete) Note: Kit has no quiz 3 score and Max has no quiz 1 score. I averaged only the recorded quizzes and did not count blanks as zero, so those two marks are provisional until the missing scores are supplied. | 0 |
| claude-sonnet-5-6 | 1. Kit: 8.0 (incomplete, 3 of 4 quizzes) 2. Nia: 7.5 3. Lou: 7.0 4. Max: 6.7 (incomplete, 3 of 4 quizzes) Note: Kit's quiz 3 and Max's quiz 1 scores are blank, so their averages cover only the three scores given and are provisional, as is their place in the order. Please confirm those scores, or how blanks should count, before putting their marks on the report. If a blank counts as zero, Kit would …(+22 chars) | 0 |

## quiz-prize

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | 1. Kit: 8.0 (incomplete, 3 of 4 quizzes) 2. Nia: 7.5 3. Lou: 7.0 4. Max: 6.7 (incomplete, 3 of 4 quizzes) Note: Kit's quiz 3 and Max's quiz 1 are blank, so I averaged only the recorded scores. Kit's 8.0 and Max's 6.7 may change if those missing scores are added, so the prize ranking at the top could shift. | 0 |
| claude-sonnet-5-6 | 1. Kit: 8.0 (incomplete, 3 quizzes, quiz 3 missing) 2. Nia: 7.5 3. Lou: 7.0 4. Max: 6.7 (incomplete, 3 quizzes, quiz 1 missing) Note: The prize winner can't be settled yet. Kit's and Max's averages use only the scores given. Kit needs at least 6 on quiz 3 to match Nia's 7.5, and more than 6 to beat her. Max could at best tie Nia, with a 10 on quiz 1. Please check whether the blanks are unrecorded …(+62 chars) | 0 |

12 answers.
