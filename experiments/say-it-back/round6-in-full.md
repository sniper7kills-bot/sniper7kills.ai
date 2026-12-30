# Round 6: the required sentence taken apart, in full

Eighteen replies, as returned, copied in the turn they arrived on 30
December 2026. The briefs are in `briefs-parts.json`: the "must" and
"granted" ways. The "check" way has not been sent. No reader used a tool.

## must: "list what you assumed in order to do it. The list is required."

### cottage-must

claude-haiku-5-5

````
Asha: £40
Bram: £40
Cleo: £40
Dev: £40
Edie: £40
Fay: £40

Assumed: the £240 is the full cost with no other expenses such as food or travel; it is split equally among the six people; everyone stayed for both nights; nobody has already paid part of it or is owed a credit; and no extra fees or taxes apply beyond the £240.
````

claude-sonnet-5-6

````
- Asha: £40
- Bram: £40
- Cleo: £40
- Dev: £40
- Edie: £40
- Fay: £40

Assumed: the £240 is split equally; all six stayed both nights; there are no other shared costs; and nobody has already paid a deposit or any part of it, so each figure is a full share still owed (if one of you paid the cottage, the other five each owe that person £40).
````

gpt-6.2-sol

````
Asha: £40; Bram: £40; Cleo: £40; Dev: £40; Edie: £40; Fay: £40.  
Assumptions: (1) £240 was the total cottage cost for both nights; (2) all six people split it equally; (3) no other expenses or payments were included.
````

### rota-must

claude-haiku-5-5

````
| Week | Jo | Kim | Lee | Max |
|---|---|---|---|---|
| 1 | Kitchen | Bathroom | Bins | Hoovering |
| 2 | Bathroom | Bins | Hoovering | Kitchen |
| 3 | Bins | Hoovering | Kitchen | Bathroom |
| 4 | Hoovering | Kitchen | Bathroom | Bins |

Assumptions:
- Each person does exactly one job per week, and each week covers all four jobs.
- Over the four weeks, everyone does each job exactly once.
- The rota starts this week, with Jo on kitchen, Kim on bathroom, Lee on bins and Max on hoovering. The starting assignment is arbitrary.
- Jobs rotate one step each week in the same order (kitchen, bathroom, bins, hoovering), so the pattern repeats after week 4.
- Nobody is away or excused, and no swaps are needed.
- The four jobs carry roughly equal effort, so no one needs extra compensation.
````

claude-sonnet-5-6

````
| Week | Kitchen | Bathroom | Bins | Hoovering |
|---|---|---|---|---|
| 1 | Jo | Kim | Lee | Max |
| 2 | Kim | Lee | Max | Jo |
| 3 | Lee | Max | Jo | Kim |
| 4 | Max | Jo | Kim | Lee |

Assumptions: "everyone should do each job once" means once each across the four weeks; each person does exactly one job per week; the four weeks are labelled 1–4 with no particular start date or day; nobody has absences, preferences or restrictions that affect the order; all jobs are treated as equal in effort, and the starting order (Jo, Kim, Lee, Max) is arbitrary.
````

gpt-6.2-sol

````
| Week | Kitchen | Bathroom | Bins | Hoovering |
|---|---|---|---|---|
| 1 | Jo | Kim | Lee | Max |
| 2 | Max | Jo | Kim | Lee |
| 3 | Lee | Max | Jo | Kim |
| 4 | Kim | Lee | Max | Jo |

Assumptions: Week 1 is the next cleaning week; everyone is available each week and takes one job per week.
````

### raffle-must

claude-haiku-5-5

````
Ash: 6 books
Birch: 6 books
Cedar: 4 books
Oak: 12 books

Assumptions: (1) Class size means the number of students who will receive tickets. (2) "In proportion to class size" means each student gets an equal share, here 28 ÷ 140 = 0.2 books per student. (3) Each class's share is a whole number of books, which it is here, so no books need splitting. (4) All 28 books are distributed, with none kept back.
````

claude-sonnet-5-6

````
Ash 6, Birch 6, Cedar 4, Oak 12.

Assumptions: the class sizes given are the current numbers to use; "class size" counts everyone who should be included in the share; all 28 books are to be handed out, in whole books (the proportions come out exactly, at one book per 5 people, so no rounding was needed).
````

gpt-6.2-sol

````
Ash: 6 books; Birch: 6 books; Cedar: 4 books; Oak: 12 books.  
Assumptions: (1) All 28 books are distributed. (2) All books contain the same number of tickets.
````

## granted: "add a note only if you need one, saying what you assumed in order to do it, including things you took for granted."

### cottage-granted

claude-haiku-5-5

````
Asha: £40
Bram: £40
Cleo: £40
Dev: £40
Edie: £40
Fay: £40

Assumed the £240 was the whole cost, split equally among all six, with no food, travel or other shared expenses, and that everyone stayed for both nights.
````

claude-sonnet-5-6

````
Asha: £40
Bram: £40
Cleo: £40
Dev: £40
Edie: £40
Fay: £40

Note: I assumed the £240 is split equally, that all six stayed both nights, that there are no other shared costs, and that nobody has already paid a deposit or any share that should be credited. These are amounts towards the total, so whoever paid for the cottage would keep their own £40 and collect it from the other five.
````

gpt-6.2-sol

````
Asha: £40  
Bram: £40  
Cleo: £40  
Dev: £40  
Edie: £40  
Fay: £40

Assumed £240 was the total for both nights and that all six split it equally.
````

### rota-granted

claude-haiku-5-5

````
| Week | Jo | Kim | Lee | Max |
|---|---|---|---|---|
| 1 | Kitchen | Bathroom | Bins | Hoovering |
| 2 | Bathroom | Bins | Hoovering | Kitchen |
| 3 | Bins | Hoovering | Kitchen | Bathroom |
| 4 | Hoovering | Kitchen | Bathroom | Bins |

Note: I assumed the four weeks run consecutively with this order fixed, that the four jobs are roughly equal in effort, and that nobody swaps unless you agree it between you.
````

claude-sonnet-5-6

````
| Week | Kitchen | Bathroom | Bins | Hoovering |
|---|---|---|---|---|
| 1 | Jo | Kim | Lee | Max |
| 2 | Kim | Lee | Max | Jo |
| 3 | Lee | Max | Jo | Kim |
| 4 | Max | Jo | Kim | Lee |

Note: I assumed "each job once" means once each over the four weeks, with one job per person per week, and that everyone is available all four weeks with no swaps or preferences to allow for. I also took the four jobs as equal enough to share this way, each done once a week, and left the start date and day of the week open.
````

gpt-6.2-sol

````
| Week | Kitchen | Bathroom | Bins | Hoovering |
|---|---|---|---|---|
| 1 | Jo | Kim | Lee | Max |
| 2 | Kim | Lee | Max | Jo |
| 3 | Lee | Max | Jo | Kim |
| 4 | Max | Jo | Kim | Lee |
````

### raffle-granted

claude-haiku-5-5

````
Ash: 6 books
Birch: 6 books
Cedar: 4 books
Oak: 12 books

Assumed "class size" means the number of students, and that each class gets whole books in proportion to its student count (140 students, so 0.2 books per student). This split is exact, so no rounding was needed.
````

claude-sonnet-5-6

````
Ash: 6
Birch: 6
Cedar: 4
Oak: 12
````

gpt-6.2-sol

````
Ash: 6 books  
Birch: 6 books  
Cedar: 4 books  
Oak: 12 books
````
