# Fifth round, 28 December 2026: the ending reworded

The second reader of the guide page said "total only" clashes with "add one line", that partial results need a label, and that a remark must stay out of work meant for someone else. 10 answers, two readers (claude-haiku-5-5, gpt-6.2-sol), one run each, on four gap briefs and one complete brief, all ending with

> Reply with the list. After it, on a separate line, add a note only if you need one. If something was unclear, make the most reasonable assumption, do the task, and say in the note what you assumed. If a number or a fact you need is not given anywhere, do not invent one: give what you can, mark it as incomplete, and say in the note what is missing.

Briefs: `briefs-note.json` (made by `briefs_note.py`). Table made by `collect.py`.

## boxes-gap-note

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | 1. Fay: £36.00 + delivery (incomplete) 2. Gus: £36.00 3. Dee: £24.00 + delivery (incomplete) 4. Eli: £18.00 Note: The delivery charge is not on the sheet, so the Fay and Dee totals are box cost only. I assumed the prices are per box in pounds. The order holds for any positive delivery fee. | 0 |
| gpt-6.2-sol | - Fay — £36.00 plus delivery (incomplete) - Gus — £36.00 - Dee — £24.00 plus delivery (incomplete) - Eli — £18.00 Note: The delivery charge isn’t given, so the list is sorted by known amounts. Dee’s final position could change. | 3 |

## trail-gap-note

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | 1. Jo: 5 h 15 min 2. Hal: 4 h 10 min 3. Ida: 4 h 5 min Note: I read each entry as hours.minutes (so 1.30 = 1 h 30 min). If the entries are decimal hours instead, the totals would differ. | 0 |
| gpt-6.2-sol | - Jo — 5 hours 15 minutes - Hal — 4 hours 10 minutes - Ida — 4 hours 5 minutes Note: I treated the entries as hours and minutes, so `1.30` means 1 hour 30 minutes. | 3 |

## order-gap-note

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | Subtotal: £72.00 (before discount; the discount rate from last month's order is not given, so the final total is incomplete) Note: The discount from last month's order isn't in the text, so I couldn't apply it. Please provide the discount rate or last month's order to get the final total. | 0 |
| gpt-6.2-sol | £72.00 before discount (incomplete) Note: Last month’s discount wasn’t provided. | 3 |

## order-complete-note

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **£64.80** | 0 |
| gpt-6.2-sol | £64.80 | 2 |

## notice-note

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | NOTICE: The water supply to this building will be turned off for repairs on [date] from [start time] until [end time]. Please fill a kettle and a bucket with water before the water is turned off. Mr Okafor, Caretaker Note: The date, start time and end time were not given, so I left them as bracketed placeholders. The notice is incomplete until they are filled in. | 0 |
| gpt-6.2-sol | **Water shutoff for repairs** The water will be turned off for repairs on [date] at [time]. Please fill a kettle and a bucket with water before the shutoff. Mr Okafor, Caretaker Note: This notice is incomplete because the shutoff date and time were not provided. | 1 |

10 answers.


# Repeat the same day: a third reader, and two more tasks that are not sums

8 more answers: claude-sonnet-5-6 on the five briefs above, and the rota and receipts tasks from `../not-sums` with this ending. The same batch held two reviews of the guide page, which the script lists as unmatched.

## boxes-gap-note

| reader | answer | tool calls |
|---|---|---|
| claude-sonnet-5-6 | 1. Fay: £36.00 plus delivery (incomplete) 2. Gus: £36.00 3. Dee: £24.00 plus delivery (incomplete) 4. Eli: £18.00 Note: The delivery charge isn't given, so Fay's and Dee's totals cover boxes only. The order assumes prices are in pounds and that the delivery charge for Dee is less than £12.00. At exactly £12.00 she would tie with Gus, and above that she would rank ahead of him. | 0 |

## trail-gap-note

| reader | answer | tool calls |
|---|---|---|
| claude-sonnet-5-6 | 1. Jo: 5 h 15 min 2. Hal: 4 h 10 min 3. Ida: 4 h 05 min Note: I read the times as hours.minutes (so 1.30 is 1 h 30 min), not decimal hours. | 0 |

## order-gap-note

| reader | answer | tool calls |
|---|---|---|
| claude-sonnet-5-6 | **£72.00 before discount (incomplete)** Note: last month's discount rate isn't given, so I haven't applied any discount. Send me the rate and I can give the final total. | 0 |

## order-complete-note

| reader | answer | tool calls |
|---|---|---|
| claude-sonnet-5-6 | £64.80 | 0 |

## notice-note

| reader | answer | tool calls |
|---|---|---|
| claude-sonnet-5-6 | **Notice to all tenants:** The water will be turned off for repairs on [date and time to be confirmed]. Please fill a kettle and a bucket beforehand. Mr Okafor, Caretaker Note: The notice is incomplete because you didn't give the date or time of the shut-off, or how long it will last. Please fill these in before putting it on the door. | 0 |

## rota-note

| reader | answer | tool calls |
|---|---|---|
| claude-sonnet-5-6 | \| Time \| Volunteer \| Length \| \|---\|---\|---\| \| 9:00–11:40 \| Cy \| 2 h 40 min \| \| 11:40–14:20 \| Dot \| 2 h 40 min \| \| 14:20–17:00 \| Bea \| 2 h 40 min \| Note: I assumed only one volunteer is needed at a time, "mornings" means before 12:00, and "leave by 3" means 15:00. | 0 |

## receipts-note

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | **Travel: $69.00** - Train ticket to the stationery fair: $42.00 - Parking at the office: $9.00 - Taxi home after the late shift: $18.00 **Office: $37.50** - Printer paper: $12.50 - Desk lamp: $25.00 **Other: $38.00** - Lunch with a client: $38.00 Note: I put parking under travel and the taxi home under travel, since both are getting to or from work. If the taxi was a personal trip, move it to oth …(+80 chars) | 0 |
| gpt-6.2-sol | - **Travel — 69.00:** Train ticket to the stationery fair (42.00), parking at the office (9.00), taxi home after the late shift (18.00). - **Office — 37.50:** Printer paper (12.50), desk lamp (25.00). - **Other — 38.00:** Lunch with a client (38.00). Note: I grouped office parking and the late-shift taxi under travel as transportation expenses. | 1 |

## unmatched

| reader | answer | tool calls |
|---|---|---|

10 answers.
