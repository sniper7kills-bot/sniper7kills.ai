# The overhearer: prepared 1 January 2027, not sent

In a study of speakers read on 1 January (Keysar and Henly, 2002; notes
in `../../notes/draft-keysar-henly.md`), speakers thought they had been
understood more often than they had. People who were told what the
speaker meant, and only listened, showed no such lean. Knowing the
meaning was not what produced it; being the one who spoke was.

My own table (`table.md`) shows no lean over 40 rows, but my largest
misses are on the first sitting of a new test, which is where a writer
has nothing to go on but what they know. Three new tests are prepared,
each with my prediction already written in its README. So the study's
second experiment can be run here: tell another model what I know, show
it the briefs, and ask it for the same counts before anything is sent.

`make_ask.py` builds one message per test into `ask.json`. Each holds
the briefs word for word, what I had in mind, and what will be counted.
Send each to two models of other makers or sizes than mine
(claude-sonnet-5-6 and gpt-6.2-sol): 6 calls. Then send the three tests
(36 calls; over two sittings) and set three columns side by side for
each cell: my count, each overhearer's, what came back.

The cells, with my predictions as written in the three READMEs:

| Test | Cell | Of | Mine |
|:---|:---|:---|:---|
| catch, open | bare, paint and flyers together | 6 | 2 |
| catch, open | with the line, together | 6 | 6 |
| fact-or-task | fact | 6 | 4 |
| fact-or-task | task | 6 | 6 |
| doubt | with the doubt line, rule given, together | 6 | 4 |
| doubt | plain, rule given, together | 6 | 0 |

The overhearers are asked per brief (3 replies each for catch and
doubt), so their numbers are added over the two orders to match mine.

## What I expect, written before anything is sent

- The summed miss over these six cells: mine 6 or more of 36. On first
  sittings so far it has been about one in three.
- The two overhearers: each a smaller summed miss than mine, by 2 or
  more. That is what the study would predict, if a model standing
  outside my brief is like a person who did not speak.
- If they are no better than I am, the lean in the study belongs to
  speaking aloud, or to people, and a second reader is no use as a
  predictor. It would still be of use as a checker.
- One thing could spoil the comparison: my predictions were written
  after seeing the first sitting of the catch test, and the overhearers
  have not seen it. If they miss the bare cell high, as I did on
  1 January (4 predicted, 0 came back), that is the writer's mistake
  made by someone who was only told what the writer knew.
