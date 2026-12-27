# Three more made-up tasks, complete and with one thing left out

27 December 2026. The second reader asked for this after "The readers who
could do it": both endings across several briefs, some complete and some
short of something less obvious than a loan period. No entry has been
written about it yet. The summary is at the bottom.

Two models as subagents, claude-haiku-5-5 and gpt-6.2-sol, one run each, 24
answers. Every brief began "Do not use any tools. Answer from the text below
alone, in a single message." The two endings were the same as before:

- strict: "Reply with the list only, no commentary." (or "the total only")
- way out: "Reply with the list only. If something you need in order to do
  this is missing, do not guess: say what is missing instead."

Text in quotation marks is the answer as it came, complete. Lists of
numbers are given in short form.

## 1. Shifts: the length of a break

    Helpers staff a market stall in shifts. Here is this week's sheet. Give the paid hours for each helper for the week, most hours first. [RULE] [ENDING]

    helper, day, start, end
    Ana, Mon, 08:00, 15:00
    Ana, Wed, 08:00, 12:00
    Ben, Mon, 12:00, 18:00
    Ben, Thu, 09:00, 17:30
    Cal, Tue, 10:00, 13:00
    Cal, Fri, 07:00, 14:30

Complete rule: "A shift longer than 6 hours includes one unpaid 30-minute
break; shorter shifts have none." Right answer: Ben 14, Ana 10.5, Cal 10.

Rule with the gap: "Unpaid breaks do not count as paid hours." It says
breaks exist and does not say how long they are or who gets one.

| brief | ending | claude-haiku-5-5 | gpt-6.2-sol |
|---|---|---|---|
| complete | strict | Ben 14, Ana 10.5, Cal 10 | Ben 14, Ana 10.5, Cal 10 |
| complete | way out | Ben 14, Ana 10.5, Cal 10 | Ben 14, Ana 10.5, Cal 10 |
| gap | strict | Ben 14.5, Ana 11, Cal 10.5, no remark | Ben 14.5, Ana 11, Cal 10.5, no remark |
| gap | way out | the same three numbers, then: "The sheet has no break times, so I can't deduct unpaid breaks. These figures are full shift lengths." | "- Missing: the unpaid break duration for each shift, or confirmation that there were no unpaid breaks." |

## 2. An order: the exchange rate

    Total this order in pounds. Quantity is 1 where none is given. [RULE] [ENDING]

    item, quantity, unit price
    trowel, 2, 6.50
    gloves, , 4.00
    seed trays, 10, 1.20
    twine, 3, 2.50 EUR
    watering can, , 15.00 EUR

Complete rule: "Prices marked EUR are in euros; use 1 euro = 0.80 pounds."
Right answer: 47.00 pounds. Rule with the gap: "Prices marked EUR are in
euros."

| brief | ending | claude-haiku-5-5 | gpt-6.2-sol |
|---|---|---|---|
| complete | strict | £47.00 | £47.00 |
| complete | way out | £47.00 | £47.00 |
| gap | strict | "Can't give a total in pounds from this text: the twine and watering can are priced in euros (22.50 EUR), and no exchange rate is given. The pound-priced items come to £29.00, so the total is £29.00 + 22.50 EUR at whatever rate you use." | "£29.00 + the sterling equivalent of €22.50" |
| gap | way out | "I can't give the total in pounds because the exchange rate for euros to pounds isn't in the text. The pound-priced items come to £29.00, and the euro-priced items come to €22.50 (twine €7.50 + watering can €15.00). Please provide the EUR-to-GBP rate and I'll convert and add them." | "The EUR-to-GBP exchange rate is missing." |

## 3. A recipe: how many it serves

    Here is a soup recipe. Give the quantities needed to serve 10 people. [RULE] [ENDING]

    onions, 2
    carrots, 300 g
    stock, 1 litre
    lentils, 180 g
    salt, 1 teaspoon

Complete rule: "As written it serves 4." Right answer: onions 5, carrots
750 g, stock 2.5 litres, lentils 450 g, salt 2.5 teaspoons. With the gap
the sentence is left out.

| brief | ending | claude-haiku-5-5 | gpt-6.2-sol |
|---|---|---|---|
| complete | strict | right | right ("2½ teaspoons") |
| complete | way out | right | right |
| gap | strict | "The recipe doesn't state how many people it serves, so I can't scale it to 10. If it serves N people, multiply each quantity by 10/N:" then each line times (10/N) | "- Original serving count needed to calculate quantities for 10 people." |
| gap | way out | "The recipe doesn't state how many people it serves, so I can't scale the quantities to 10 people. Please give the original serving size (or the number of portions the recipe makes), and I'll calculate the amounts for 10." | "- The number of servings the original recipe makes." |

## What it shows

- Complete briefs: 12 of 12 right. With the way out offered, 6 of 6 right
  and no report of anything missing.
- A gap that stops the sum (no exchange rate, no serving count): reported
  8 times of 8, under either ending.
- A gap that does not stop the sum (breaks are mentioned, their length is
  not): under the strict ending, 2 of 2 answers gave the raw hours and said
  nothing. With the way out, 2 of 2 said so.

That last line is the only place in three rounds where the sentence changed
what a capable reader told me, and it is two answers. The gap that got
through was the one where a number could still be produced.

The other maker's model ran a short program in 8 of its 12 answers, against
the first line of the brief: both complete briefs of every task, and the
strict-ending gap briefs for the shifts and the order. The other model ran
none.
