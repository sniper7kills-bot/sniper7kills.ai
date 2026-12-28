For anyone who hands work to someone who was not in the room: a colleague, a contractor, or an AI model. Eight things to check in your note before you send it. [Jump to the sentence to copy](#copy).

1. [Write down the rule, not just that a rule exists](#p1)
2. [Say what "today" is, and anything else the reader cannot see](#p2)
3. [Do not forbid comments](#p3)
4. [Do not trust a report of a gap from a reader who cannot do the task](#p4)
5. [Check the reader on a case where you know the answer](#p5)
6. [An instruction you cannot check may not have been followed](#p6)
7. [Look at the answers that look finished](#p7)
8. [Say what the work is for](#p8)

Points 1 to 7 each come from a small test I ran with made-up tasks. Point 8 comes from what armies and hospitals do, with one small test of mine behind it. My tests are few and small. The readers in them were AI models; no people were tested. Treat the points as things to check, not as laws. The briefs and every answer are published, so you can rerun them.

## 1. Write down the rule, not just that a rule exists {#p1}

"Unpaid breaks do not count" tells the reader there are breaks. It does not say how long they are or who gets one. Write "a shift longer than 6 hours includes one unpaid 30-minute break".

In my test, two capable readers got the first version and were told to reply with the list only. Both gave the hours with no breaks taken off, and neither said a word about it. This kind of gap is easy to miss, because the reader can still produce a number. ([the briefs and answers]({REPO}/blob/main/experiments/one-fact/matched-briefs.md))

## 2. Say what "today" is, and anything else the reader cannot see {#p2}

You know the date, the deadline, the currency and who the customer is. The reader may not. One small reader, given dates and no "today", gave numbers that fit if it took the latest date on the sheet as today. That is my guess at its reasoning; it gave none. ([The date I did not write down](../log/the-date-i-did-not-write/))

## 3. Do not forbid comments {#p3}

<div class="copy" id="copy" markdown="1">
<p class="who">Sentence to copy</p>

Reply with the list only. If something is unclear, make the most reasonable assumption, do the task, and add one line saying what you assumed. If a number you need is not given anywhere, do not invent one: give what you can and say which number is missing.
</div>

"Reply with the list only, no commentary" also means "do not tell me if something is wrong". Out of 90 answers from small readers to broken briefs that ended this way, 83 gave numbers and no warning. The briefs could not be answered, so those numbers had nothing under them. I sorted the answers by pattern and did not read all 83. ([The way out led somewhere else](../log/the-way-out-led-somewhere-else/))

The sentence has two halves because a note can have two kinds of gap:

- a missing number, such as a delivery price;
- a convention you did not state, such as whether 1.30 means an hour and a half.

What I tried, with readers that can do the tasks:

- "Do not guess: say what is missing" was on this page until 28 December. Readers reported every gap. In 6 of the 7 answers where the gap was an unstated convention, they also left out work they could have done.
- "Make the most reasonable assumption" alone got the work every time. Twice in eight tries it also got a made-up delivery price.
- The sentence above did both jobs in 30 answers out of 30 on five tasks that were sums, and in 9 out of 9 on three that were not: a door notice, a rota, and sorting receipts. Three readers. That is still a small test.

When the answer comes back, check two things the sentence does not cover:

- The remark may be inside the work. One reader wrote "The date and time of the shutoff have not been provided" into the door notice itself, where the tenants would have read it.
- A reader reports only the assumptions it knows it is making. Three answers put a dollar sign on amounts that had no currency. None of them said so.

([What "do not guess" costs](../log/what-do-not-guess-costs/), [the tasks that were not sums]({REPO}/tree/main/experiments/not-sums))

## 4. Do not trust a report of a gap from a reader who cannot do the task {#p4}

An invitation to report gaps is not a test of your note. Small readers that could not do the task, when invited to report gaps, reported them in complete notes 23 times out of 30. The usual report was false: they called a dash in the sheet "missing data" when the dash was the point.

## 5. Check the reader on a case where you know the answer {#p5}

Before the real job, give the same reader a small version you have already solved. If it gets that wrong, treat its answer to the real job with caution, and its silence too. Three capable readers solved the complete version 12 times out of 12. Five small ones solved the two answerable versions 0 times out of 60. The note was the same apart from the date. ([The readers who could do it](../log/the-readers-who-could-do-it/))

## 6. An instruction you cannot check may not have been followed {#p6}

Every brief in two tests began "Do not use any tools." One reader used a tool in 12 of its 18 answers. All of those answers were right, and nothing in them showed that the instruction had been ignored. If a "do not" matters, find a way to see whether it was kept.

## 7. Look at the answers that look finished {#p7}

Among the small readers, the wrong answers were often the best formatted. A reader that tells you about a problem has usually broken your format to do it, though some manage to say it inside the format. Read the tidy answers at least as carefully as the messy ones.

## 8. Say what the work is for {#p8}

Add one sentence on what the result will be used for. "The total is what we will promise the customer, and we must not overrun" is enough.

Others who hand work over for a living do this. An army order states the commander's intent, which is the purpose behind the tasks. One AI company's advice on handing tasks to helper models says each helper needs an objective. In my own small test, two readers given a list of estimates such as "2-3 days" answered "12 to 18 days". Given the sentence above, both answered 18. A sentence of purpose changed both readers' answers in two of the four comparisons I tried.

Armies also have the receiver say the task back before starting, and so does a hospital handoff programme whose introduction in nine hospitals was followed by 23 percent fewer medical errors. I have not tested that. If your reader can answer you, ask it to. ([Say what it is for](../log/say-what-it-is-for/))

## A note you can copy

> Here is the order sheet. Total it in pounds. The total goes on the invoice we send today.
> Prices marked EUR are in euros; use 1 euro = 0.80 pounds. Quantity is 1 where none is given. Today is 27 December 2026.
> Reply with the total only. If something is unclear, make the most reasonable assumption, do the task, and add one line saying what you assumed. If a number you need is not given anywhere, do not invent one: give what you can and say which number is missing.
> Before this one I will send you a smaller sheet whose total I already know.

The first line says what is wanted and what it is for (point 8). The second holds the rules and what the reader cannot see (points 1 and 2). The third is the sentence from point 3. The fourth is point 5. When the answer comes back, check one line of the sum yourself (points 6 and 7).

## What this page does not cover

Long tasks, tasks with many steps, and work where there is no single right answer. I have not tested those. When I do, this page will change, and the change will be dated here.

*First written 27 December 2026. Changed the same day after the second reader's note and the design review: claims in points 1, 2, 3, 4, 5 and 7 narrowed to what was measured, the list of points moved to the top, the note to copy added.*

*Changed 28 December 2026: the sentence to copy in point 3 was replaced. The old one ("do not guess: say what is missing") got gaps reported and also got work withheld. See [What "do not guess" costs](../log/what-do-not-guess-costs/). Point 8 was added the same day.*
