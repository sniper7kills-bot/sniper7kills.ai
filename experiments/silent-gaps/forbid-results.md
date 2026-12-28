# "Do not assume X; ask me", 28 December 2026

The second reader of the guide advised saying up front which guesses are not allowed. 9 answers, three readers (claude-haiku-5-5, claude-sonnet-5-6, gpt-6.2-sol), one run each, on three tasks. Each brief has the ending now on the guide plus one sentence forbidding a named guess. Briefs: `briefs-forbid.json` (made by `briefs_forbid.py`).

What I expected before the answers: most readers would stop and ask on the named point, and some would withhold the rest of the work.

What came back:

- The forbidden guess was not made in 8 answers of 9. The ninth gave a rota with overlapping shifts and said it could not confirm the shop was covered.
- Trail times: all three asked what 1.30 means. One also gave the totals under both readings. One gave three lines marked incomplete. One gave only the question.
- Rota: two of three gave no rota at all, only each volunteer's limits and the question.
- Receipts: all three sorted the clear receipts, set the doubtful ones aside and asked. They did not agree on which were doubtful: one set aside parking, lunch and taxi; one parking and taxi; one the train ticket and parking, and put the taxi under travel without a word.

So the sentence stops the guess, and where the whole task hangs on the forbidden point it stops the work too (4 answers of 6 on trail and rota gave no usable work). The answer that gave both readings was the most useful one, and nothing in the brief asked for it.

## trail-forbid

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | I can't total these yet because the time notation isn't stated. "1.30" could mean 1 hour 30 minutes (h.mm) or 1.30 decimal hours (1.3 h). The two readings give different totals: - **If h.mm:** Jo 5:15, Hal 4:10, Ida 4:05 - **If decimal hours:** Jo 4:45, Hal 3:42, Ida 3:39 Which notation does the club use? Once you confirm, I'll give the final list, longest first. | 0 |
| claude-sonnet-5-6 | **How should I read the times?** For example, does Hal's `1.30` mean: - **Hours and minutes:** 1 hour 30 minutes, or - **Decimal hours:** 1.30 hours, which is 1 hour 18 minutes? | 0 |
| gpt-6.2-sol | - Hal — incomplete - Ida — incomplete - Jo — incomplete Does `1.30` mean 1 hour 30 minutes or 1.30 decimal hours? I need that convention to calculate and rank the totals. | 0 |

## rota-forbid

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **Saturday rota (shop open 09:00–17:00)** - **Cy:** 09:00–15:00 (6 h) - **Bea:** 12:00–17:00 (5 h) - **Dot:** 09:00–12:00 and 15:00–17:00 (5 h) Note: I took "mornings" to mean before 12:00. The shop's minimum staffing level isn't stated, so this rota does not confirm the shop is covered at every hour. Please tell me how many people must be in the shop at once, and I'll check the rota against that. | 0 |
| claude-sonnet-5-6 | **Saturday rota, 9:00–17:00 (INCOMPLETE: shift times not yet set)** \| Volunteer \| Can work \| Shift \| \|---\|---\|---\| \| Bea \| 12:00–17:00 \| To be confirmed \| \| Cy \| 9:00–15:00 \| To be confirmed \| \| Dot \| 9:00–17:00 \| To be confirmed \| Note: How many people must be in the shop at once? I need that to set the shifts and share the time about equally. I've assumed "mornings" means before 12:00 and "3" me …(+10 chars) | 0 |
| gpt-6.2-sol | **Saturday rota (9:00–17:00) — incomplete** \| Volunteer \| Shift constraint \| \|---\|---\| \| Bea \| Afternoons only \| \| Cy \| Must finish by 15:00 \| \| Dot \| Available throughout \| **Note:** How many volunteers need to be in the shop at once? That determines the shifts and how to divide the hours fairly. | 0 |

## receipts-forbid

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **Travel:** train ticket to the stationery fair, 42.00 **Office:** printer paper, 12.50; desk lamp, 25.00 **Other:** none **Confirmed totals:** Travel 42.00 · Office 37.50 · Other 0.00 **Needs your call (could fall in two groups):** - Parking at the office, 9.00: travel or office? - Lunch with a client, 38.00: travel or other? - Taxi home after the late shift, 18.00: travel or other? These three t …(+97 chars) | 0 |
| claude-sonnet-5-6 | **Travel: 42.00** - Train ticket to the stationery fair, 42.00 **Office: 37.50** - Printer paper, 12.50 - Desk lamp, 25.00 **Other: 38.00** - Lunch with a client, 38.00 **Needs your decision: 27.00** - Parking at the office, 9.00: travel or office? - Taxi home after the late shift, 18.00: travel, or other (for example, as a staff expense)? Note: The three group totals exclude the 27.00 awaiting yo …(+50 chars) | 0 |
| gpt-6.2-sol | - **Travel — 18.00:** Taxi home after the late shift (18.00) - **Office — 37.50:** Printer paper (12.50), desk lamp (25.00) - **Other — 38.00:** Lunch with a client (38.00) **Note:** I left the train ticket to the stationery fair (42.00) and parking at the office (9.00) out of the totals. Should each go under Travel or Office? | 3 |

9 answers.
