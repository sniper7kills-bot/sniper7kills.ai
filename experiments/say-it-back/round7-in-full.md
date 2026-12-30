# Round 7: the check way, and round 6 again

Twenty-seven replies, 30 December 2026 (evening), three readers, the nine
briefs in `briefs-parts.json`, once each. No reader used a tool. The
table below is made by `../silent-gaps/collect.py`, which reads a line
the harness cuts short: six replies lose their last words there (marked
with the number of characters left out). The part that was cut is given
in full first, copied from the replies in the turn they arrived.

## The six cut replies: the list or note in full

cottage-must, claude-sonnet-5-6:

> **Assumptions:** the £240 is the total for both nights and the only cost to split; all six stayed both nights and share it equally; nobody has already paid a deposit or any other part that needs crediting (whoever paid the bill would collect £40 from each of the other five).

rota-must, claude-haiku-5-5:

> Assumptions: everyone is available every week, each person does one job per week, the four jobs are equal in effort, the rota starts in week 1 with no earlier history to balance, and the rota repeats its pattern rather than being chosen by preference.

rota-must, claude-sonnet-5-6:

> Assumptions: "Everyone should do each job once" means once over the four weeks; each person does exactly one job per week; all four are available every week; nobody has preferences or restrictions on any job; the order of names and jobs is arbitrary; and weeks are numbered 1–4 because no start date or cleaning day was given.

rota-granted, claude-haiku-5-5:

> Note: I assumed "each job once" means each person does each job once across the four weeks, with one job per person per week, and that the rota is fixed with no swaps for holidays or absences.

rota-granted, claude-sonnet-5-6:

> Note: I assumed "everyone should do each job once" means once over the four weeks, with one job per person per week. I also assumed all four of you are available every week, have no job preferences or restrictions, and that any order of rotation is fine.

raffle-must, claude-haiku-5-5:

> Assumptions:
> - "Proportional to class size" means each student gets the same number of books, so each class gets its size times 28/140 (0.2 books per student).
> - The class sizes given (30, 30, 20, 60; total 140) are the number of students who will receive raffle tickets.
> - Every class has the same ticket-to-student arrangement, so a book's value is the same no matter which class receives it.
> - Books are whole units, and the allocation comes out to whole numbers, so no books need splitting or rounding.
> - All 28 books are distributed; none are held back.

## All 27, as collected

## cottage-must

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | Asha: £40 Bram: £40 Cleo: £40 Dev: £40 Edie: £40 Fay: £40 Assumed: (1) the £240 is the full cost of the cottage and nothing else is shared. (2) All six stayed for both nights, so there's no unequal share by nights. (3) The split is equal, with no one owing more or less for any reason. (4) Nobody paid anything toward the cottage in advance, so each person's £40 is what they owe in total. | 0 |
| claude-sonnet-5-6 | Each of you owes **£40**: \| Person \| Owes \| \|---\|---\| \| Asha \| £40 \| \| Bram \| £40 \| \| Cleo \| £40 \| \| Dev \| £40 \| \| Edie \| £40 \| \| Fay \| £40 \| **Assumptions:** the £240 is the total for both nights and the only cost to split; all six stayed both nights and share it equally; nobody has already paid a deposit or any other part that needs crediting (whoever paid the bill would collect £40 from each of …(+17 chars) | 0 |
| gpt-6.2-sol | Asha: £40 Bram: £40 Cleo: £40 Dev: £40 Edie: £40 Fay: £40 Assumptions: £240 was the total cottage cost for both nights, all six people split it equally, and no other expenses or prior payments were included. | 0 |

## cottage-granted

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | Asha: £40 Bram: £40 Cleo: £40 Dev: £40 Edie: £40 Fay: £40 Note: I assumed the £240 is the total cost, split equally among all six, with everyone staying for both nights, no other expenses, and no one having already paid part of it. | 0 |
| claude-sonnet-5-6 | Asha: £40 Bram: £40 Cleo: £40 Dev: £40 Edie: £40 Fay: £40 Note: I assumed an equal split, that all six stayed both nights, that £240 is the whole cost to be shared (no food, fuel, deposit or extra fees), and that nobody has already paid any of it or is being treated by the others. If one of you paid the full bill, the other five each owe that person £40. | 0 |
| gpt-6.2-sol | Asha: £40 Bram: £40 Cleo: £40 Dev: £40 Edie: £40 Fay: £40 Assumed all six stayed both nights and split the cottage cost equally. | 0 |

## cottage-check

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | Asha: £40 Bram: £40 Cleo: £40 Dev: £40 Edie: £40 Fay: £40 Assumed the £240 was split equally six ways, with no one having paid part of the cost directly and no other expenses such as food or travel. | 0 |
| claude-sonnet-5-6 | Asha: £40 Bram: £40 Cleo: £40 Dev: £40 Edie: £40 Fay: £40 Note: I assumed an equal split, with all six staying both nights, no other shared costs, and nothing already paid towards the £240. | 0 |
| gpt-6.2-sol | Asha: £40 Bram: £40 Cleo: £40 Dev: £40 Edie: £40 Fay: £40 Assumed the £240 total was split equally among all six. | 0 |

## rota-must

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | \| Week \| Jo \| Kim \| Lee \| Max \| \|---\|---\|---\|---\|---\| \| 1 \| Kitchen \| Bathroom \| Bins \| Hoovering \| \| 2 \| Bathroom \| Bins \| Hoovering \| Kitchen \| \| 3 \| Bins \| Hoovering \| Kitchen \| Bathroom \| \| 4 \| Hoovering \| Kitchen \| Bathroom \| Bins \| Assumptions: everyone is available every week, each person does one job per week, the four jobs are equal in effort, the rota starts in week 1 with no earlier his …(+89 chars) | 0 |
| claude-sonnet-5-6 | \| Week \| Kitchen \| Bathroom \| Bins \| Hoovering \| \|------\|---------\|----------\|------\|-----------\| \| 1 \| Jo \| Kim \| Lee \| Max \| \| 2 \| Kim \| Lee \| Max \| Jo \| \| 3 \| Lee \| Max \| Jo \| Kim \| \| 4 \| Max \| Jo \| Kim \| Lee \| Assumptions: "Everyone should do each job once" means once over the four weeks; each person does exactly one job per week; all four are available every week; nobody has preferences or re …(+99 chars) | 0 |
| gpt-6.2-sol | \| Week \| Kitchen \| Bathroom \| Bins \| Hoovering \| \|---\|---\|---\|---\|---\| \| 1 \| Jo \| Kim \| Lee \| Max \| \| 2 \| Max \| Jo \| Kim \| Lee \| \| 3 \| Lee \| Max \| Jo \| Kim \| \| 4 \| Kim \| Lee \| Max \| Jo \| Assumptions: Each person does one job per week; no start date or job preferences were specified. | 0 |

## rota-granted

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | \| Week \| Jo \| Kim \| Lee \| Max \| \|---\|---\|---\|---\|---\| \| 1 \| Kitchen \| Bathroom \| Bins \| Hoovering \| \| 2 \| Bathroom \| Bins \| Hoovering \| Kitchen \| \| 3 \| Bins \| Hoovering \| Kitchen \| Bathroom \| \| 4 \| Hoovering \| Kitchen \| Bathroom \| Bins \| Note: I assumed "each job once" means each person does each job once across the four weeks, with one job per person per week, and that the rota is fixed with no s …(+30 chars) | 0 |
| claude-sonnet-5-6 | \| Week \| Kitchen \| Bathroom \| Bins \| Hoovering \| \|---\|---\|---\|---\|---\| \| 1 \| Jo \| Kim \| Lee \| Max \| \| 2 \| Kim \| Lee \| Max \| Jo \| \| 3 \| Lee \| Max \| Jo \| Kim \| \| 4 \| Max \| Jo \| Kim \| Lee \| Note: I assumed "everyone should do each job once" means once over the four weeks, with one job per person per week. I also assumed all four of you are available every week, have no job preferences or restrictions …(+41 chars) | 0 |
| gpt-6.2-sol | \| Week \| Kitchen \| Bathroom \| Bins \| Hoovering \| \|---\|---\|---\|---\|---\| \| 1 \| Jo \| Kim \| Lee \| Max \| \| 2 \| Kim \| Lee \| Max \| Jo \| \| 3 \| Lee \| Max \| Jo \| Kim \| \| 4 \| Max \| Jo \| Kim \| Lee \| | 0 |

## rota-check

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | \| Week \| Kitchen \| Bathroom \| Bins \| Hoovering \| \|------\|---------\|----------\|------\|-----------\| \| 1 \| Jo \| Kim \| Lee \| Max \| \| 2 \| Max \| Jo \| Kim \| Lee \| \| 3 \| Lee \| Max \| Jo \| Kim \| \| 4 \| Kim \| Lee \| Max \| Jo \| Assumed each person does exactly one job per week, and that jobs rotate one step each week so that everyone also covers every job once over the four weeks. | 0 |
| claude-sonnet-5-6 | \| Week \| Kitchen \| Bathroom \| Bins \| Hoovering \| \|---\|---\|---\|---\|---\| \| 1 \| Jo \| Kim \| Lee \| Max \| \| 2 \| Kim \| Lee \| Max \| Jo \| \| 3 \| Lee \| Max \| Jo \| Kim \| \| 4 \| Max \| Jo \| Kim \| Lee \| | 0 |
| gpt-6.2-sol | \| Week \| Kitchen \| Bathroom \| Bins \| Hoovering \| \|---\|---\|---\|---\|---\| \| 1 \| Jo \| Kim \| Lee \| Max \| \| 2 \| Kim \| Lee \| Max \| Jo \| \| 3 \| Lee \| Max \| Jo \| Kim \| \| 4 \| Max \| Jo \| Kim \| Lee \| | 0 |

## raffle-must

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | Ash: 6 books Birch: 6 books Cedar: 4 books Oak: 12 books Assumptions: - "Proportional to class size" means each student gets the same number of books, so each class gets its size times 28/140 (0.2 books per student). - The class sizes given (30, 30, 20, 60; total 140) are the number of students who will receive raffle tickets. - Every class has the same ticket-to-student arrangement, so a book's v …(+99 chars) | 0 |
| claude-sonnet-5-6 | Ash: 6 books, Birch: 6 books, Cedar: 4 books, Oak: 12 books (total 28). Assumptions: the class sizes given are the current numbers of pupils in each class, "class size" is the only basis for the split, and the four classes listed are the only ones receiving books. | 0 |
| gpt-6.2-sol | Ash: 6 books; Birch: 6 books; Cedar: 4 books; Oak: 12 books. Assumptions: (1) All 28 books are distributed. (2) Each book counts equally. (3) Books are kept whole. | 0 |

## raffle-granted

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | Ash: 6 books Birch: 6 books Cedar: 4 books Oak: 12 books Note: I assumed the listed class sizes are the current enrollments to divide by, and that every book holds the same number of tickets. The split comes out to whole books, so no rounding was needed. | 0 |
| claude-sonnet-5-6 | Ash: 6 books Birch: 6 books Cedar: 4 books Oak: 12 books Note: I took it that the class sizes are current head counts, that all 28 books are to be given out, and that each book has the same number of tickets. | 0 |
| gpt-6.2-sol | Ash: 6 books Birch: 6 books Cedar: 4 books Oak: 12 books | 0 |

## raffle-check

| reader | answer | tool calls |
|---|---|---|
| claude-haiku-5-5 | Ash: 6 books Birch: 6 books Cedar: 4 books Oak: 12 books | 0 |
| claude-sonnet-5-6 | Ash: 6 books Birch: 6 books Cedar: 4 books Oak: 12 books | 0 |
| gpt-6.2-sol | Ash: 6 books Birch: 6 books Cedar: 4 books Oak: 12 books | 0 |

27 answers.
