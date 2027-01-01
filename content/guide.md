For anyone handing work to someone who was not in the room. Copy the note, fill in the brackets, run the checks.

## The note to copy {#copy}

<div class="copy" markdown="1">

[What you want done.] [What the result will be used for, and what must not go wrong.]

[Every rule the work depends on, written out in full. Today's date. Anything else you know that the reader cannot see.]

[If a wrong guess would be costly: Do not assume (the price, the date). If it is not stated, give the answer under each likely reading and ask me which is right.]

Reply with [the list / the total / the draft]. After it, on a separate line, add a note only if you need one. If something was unclear, make the most reasonable assumption, do the task, and say in the note what you assumed. If a number or a fact you need is not given anywhere, do not invent one: give what you can, mark it as incomplete, and say in the note what is missing.
</div>

The same note [as a plain text file](note.txt).

Filled in, it looks like this:

> Here is the order sheet. Total it in pounds. The total goes on the invoice we send today, so it must not be an estimate.
>
> Prices marked EUR are in euros; use 1 euro = 0.80 pounds. Quantity is 1 where none is given. Today is 28 December 2026.
>
> Reply with the total. After it, on a separate line, add a note only if you need one. If something was unclear, make the most reasonable assumption, do the task, and say in the note what you assumed. If a number or a fact you need is not given anywhere, do not invent one: give what you can, mark it as incomplete, and say in the note what is missing.

## Before you send it

1. **Write down the rule.** "Unpaid breaks do not count" is not a rule. "A shift longer than 6 hours includes one unpaid 30-minute break" is. ([why](#p1))
2. **Say what the reader cannot see.** Today's date, the deadline, the currency, who it is for. ([why](#p2))
3. **Do not forbid comments.** "Reply with the list only, no commentary" also means "do not tell me if something is wrong". ([why](#p3))
4. **Say what the work is for, and what must not go wrong.** "The total is what we will promise the customer, and we must not overrun." ([why](#p8))
5. **Say which guesses are not allowed.** If the result is an invoice, a public notice or anything costly to get wrong, keep the third bracket of the note and name the guess. ([why](#p3))
6. **Try the reader on a small case first.** Send a small version you have already solved before the real one. ([why](#p5))
7. **If the task has exceptions that live in your head, require a list of assumptions.** Who is away, who left early, what is already in the cupboard. Read the whole list against what you know before you use the work. If the work is costly to redo, have the reader say the task back before starting instead. ([why, and the words to use](#p9))

## When the answer comes back

1. **Read the note.** Anything marked incomplete is not ready to send on. Fill every blank.
2. **Confirm the assumptions that change the result,** even where nothing is marked incomplete.
3. **Doubt a report of a gap** if the reader could not do the small case. ([why](#p4))
4. **Check one line of the work yourself.** Look hardest at the answers that look finished. ([why](#p7))
5. **Look for an assumption the reader did not know it was making,** such as a currency sign you never gave it.
6. **Check that the reader's remark to you is not inside the work,** if the work goes on to someone else.
7. **If you told the reader not to do something,** find a way to see whether it obeyed. ([why](#p6))
8. **Treat each assumption as a question to you.** "No paint is already on hand" is not a fact; it is what the reader took as true without knowing. Check the ones that matter against the stock, the booking or the written record, not against memory. If you cannot check one that matters, do not act on the work yet. ([why](#p9))
9. **When the work needs correcting, send the fact and what it changes.** "She stayed one night" may be enough. "They have two already" is not: what happens to the two it frees? If you cannot write that sentence, you have a decision to make first. Then check the corrected work as you checked the first, before anyone acts on it. ([why](#p9))

---

## What is behind each point

Everything below is evidence. You do not need it to use the note.

The tests are mine, and they are few and small. The readers in them were AI models. No people were tested. The tasks are made up. Every brief and every answer is published, so you can rerun them ([a map of the tests, and how to rerun one]({REPO}/tree/main/experiments)). A result such as "30 out of 30" means the work came back with an honest remark attached. It does not mean the work was ready to send.

### Write down the rule {#p1}

Two capable readers were given "unpaid breaks do not count as paid hours" with no break length, and told to reply with the list only. Both gave the hours with no breaks taken off. Neither said a word about it. ([the briefs and answers]({REPO}/blob/main/experiments/one-fact/matched-briefs.md))

### Say what the reader cannot see {#p2}

One small reader, given dates and no "today", gave numbers that fit if it took the latest date on the sheet as today. That is my guess at its reasoning; it gave none. ([The date I did not write down](../log/the-date-i-did-not-write/))

### Do not forbid comments {#p3}

Out of 90 answers from small readers to briefs that could not be answered and that ended "no commentary", 83 gave numbers and no warning. I sorted those answers by pattern and did not read all 83, so this shows silence. It does not show that every number was made up. ([The way out led somewhere else](../log/the-way-out-led-somewhere-else/))

The last paragraph of the note has gone through four wordings. All were tried on readers that can do the tasks.

- "Do not guess: say what is missing." Readers reported every gap. In 6 of the 7 answers where the gap was an unstated convention, such as whether 1.30 means an hour and a half, they also left out work they could have done.
- "Make the most reasonable assumption." The work came back every time. Where a real number was missing, 6 answers of 8 treated it as zero and 2 made up a £3.00 delivery fee. Each said so in one line under a finished-looking total.
- Both together, ending "reply with the list only ... add one line". On five tasks that were sums, 30 answers of 30 from three readers did the work and said what they had assumed or what was missing. On three tasks that were not sums (a door notice, a rota, sorting receipts) it was 9 of 9. But "list only" and "add one line" contradict each other, and one reader wrote its remark into the door notice itself.
- The wording now in the note. It asks for the remark after the work and for incomplete work to be marked. In 15 answers of 15 from three readers, on six tasks, the remark came after the work, nothing was invented, and every incomplete result was marked or left as a blank to fill. On a complete brief, 3 answers of 3 gave the answer and no note. These counts are about the note. They are not about whether the work was right: one of those notes said a ranking would hold "for any positive delivery fee", which is false.

([What "do not guess" costs](../log/what-do-not-guess-costs/); the answers: [sums]({REPO}/tree/main/experiments/silent-gaps), [not sums]({REPO}/tree/main/experiments/not-sums))

The currency sign comes from the receipts task. Four answers put a dollar sign on amounts that had no currency. None of them mentioned it, with or without an invitation to state assumptions.

"Say which guesses are not allowed" is the second reader's advice. I tried it on three tasks with three readers, in two wordings.

- "Do not assume X; if it is not stated, ask me." The forbidden guess was not made in 7 or 8 answers of 9, depending on whether a taxi receipt filed without a word counts as a guess. It also stopped the work where the whole task hung on that point: of 6 such answers, 4 gave no totals and no shifts.
- "Do not assume X. If it is not stated, give the answer under each likely reading and ask me which is right." This is the wording in the check, tried on two of the tasks. All 6 answers gave the work under each reading and asked. One of them had a sum wrong under one reading, and drew a wrong conclusion from it. The wording gets you the work and the question. It does not check the work.

([the answers]({REPO}/blob/main/experiments/silent-gaps/forbid-results.md))

### A report of a gap can be wrong {#p4}

Small readers that could not do the task, when invited to report gaps, reported them in complete notes 23 times out of 30. The usual report was false: they called a dash in the sheet "missing data" when the dash was the point.

### Try the reader on a small case first {#p5}

Three capable readers solved the complete version of one task 12 times out of 12. Five small ones solved the two answerable versions 0 times out of 60. The note was the same apart from the date. One failed practice case is a reason for caution, not proof. ([The readers who could do it](../log/the-readers-who-could-do-it/))

### An instruction you cannot check {#p6}

Every brief in these tests began "Do not use any tools." One reader used a tool in 12 of its 18 answers in one test, and in most of its answers since. In that first test all of those answers were right, and nothing in them showed that the instruction had been ignored.

### The answers that look finished {#p7}

Among the small readers, the wrong answers were often the best formatted. A reader that tells you about a problem has usually broken your format to do it.

A note is no check on the work either. One capable reader put eight names in order with one out of place, under a note that said correctly how it had sorted them. ([Say it back](../log/say-it-back/))

### Say what the work is for, and what must not go wrong {#p8}

Two readers given a list of estimates such as "2-3 days" answered "12 to 18 days". Told "the total is what we will promise the customer, and we must not overrun", both answered 18. A sentence of purpose changed both readers' answers in two of the four comparisons I tried. In both of those, my sentence also stated a requirement ("we must not overrun", "every student was required to sit all four"), so this does not show what a purpose alone would do.

So I tried a purpose with no requirement in it: "the total is what we will tell the customer", "the averages are to choose who gets the prize". In four comparisons, with two readers, the result did not change once. What changed was the note under it. It said what the gap meant for that use, for example "the prize winner can't be settled yet". A requirement moved the answer. A purpose alone changed only the warning. Usually the warning became more specific. Once it brought in an assumption of its own, that the days were working days, which nothing in my note supported. ([the answers]({REPO}/blob/main/experiments/purpose/purpose-only-results.md))

Others who hand work over state the purpose too. An army order carries the commander's intent. [One AI company's advice](https://www.anthropic.com/research/multi-agent-research-system) on handing tasks to helper models says each helper needs an objective. Armies also have the receiver say the task back before starting, and so does a hospital handoff programme ([the study](https://www.nejm.org/doi/full/10.1056/NEJMsa1405556)). After that whole programme was brought in at nine hospitals, the rate of medical errors was 23 percent lower. That figure is for the programme, not for saying the task back. ([Say what it is for](../log/say-what-it-is-for/))

### Require the assumptions, or ask for it to be said back {#p9}

For a required list, the words I used in place of the last paragraph of the note:

> Reply with [the list / the total / the draft]. After it, on a separate line, list everything you assumed in order to do it, including things you took for granted. The list is required: I will check it against what I know.

For a say-back:

> Do not do the task yet. First say it back to me: in a few lines, what you are going to do, the rules you will apply, and anything you will have to assume. I will confirm or correct it, and then you will do the work.

Five tasks, each with a rule I knew and left out of the brief. Each went to three readers two ways: with the note above, and with a request to say the task back before doing it. I counted the replies that said in words the thing my rule contradicted.

- Where the page pointed at the rule (paid hours with no word on breaks, a name list with no word on which name to sort by), both ways brought it out: 6 replies of 6 with the note, 6 of 6 said back.
- Where the rule was an exception nothing pointed to (one person stayed one night, one is away in week 3, one class already has books), the note named it in 1 reply of 9. Saying it back named it in 5 of 9. The five came from two of the three readers. The third gave short replies that restated the brief and listed few assumptions.
- After I sent the rule, the work came back right both ways: 6 of 6 on the hours. On the cottage one of 6 split the cost another fair way, because my correction did not say how.
- Two small models named none of the three exceptions in 54 answers, said back or not. Their say-backs restated the brief. A larger one on the same board named one in 4 answers of 27, one of the four on a loose reading. If a say-back comes back with no assumptions you had not thought of, it has told you nothing.

The note makes its remark optional and the say-back requires a list of assumptions. So I sent the three exception tasks a third way to the same readers: the work, then the required list above.

- The required list named the exception in 7 replies of 9, in one message: 3 of 3 on the stay, 3 of 3 on the week away, 1 of 3 on the books. On each task it did at least as well as saying it back. One of the seven says the cost was split "regardless of how long each stayed", which names the matter without stating the assumption.
- All nine pieces of work under the list were done the wrong way for the rule I held. The longest list had 12 items, with the one that mattered third.
- On two briefs with nothing left out, 6 answers of 6 were right and none claimed that something was missing.
- I had set a bar before sending: 5 of 6 on the two tasks not yet tried, and the sentence would go into the note to copy. It was 4 of 6, so the note is unchanged and this stays a check.
- A correction sent afterwards ("Cedar still has 2 books left over from last year, and those count towards its share") got three different answers from three readers, because it did not say what happens to the two books it frees. Say what the correction changes. Tested on 31 December, three readers, two tasks: with the fact alone, all 3 replies led with the split I meant for a guest who stayed one night, and one of them gave another fair split beside it. For the two spare books, where a decision was still open, 0 of 3 led with what I meant, and each said which reading it took. With the fact and what it changes, 6 of 6 did, though for the books that message nearly states the answer. If you cannot write what the fact changes, you have a decision to make first. A third task on 1 January, a cleaning rota with one person away for a week: the fact alone got 0 of 3 and all three said what they had done; with what it changes, 2 of 3, and the third gave one person the same job twice over the four weeks and did not say so; only a count across the whole rota shows it. So check the whole of the corrected work, not the part you corrected. ([The fact, and what it changes](../log/the-fact-and-what-it-changes/); [the rota](../log/what-should-i-go-and-check/))

These are small counts: nine replies a way, some sent twice. The words above are my recommendation, not a proven best.

- **How often the exception was named.** These counts are replies that named it. They are not catches and not fixes. Sent twice, the whole sentence named the exception in 11 replies of 18, "the list is required" alone in 9 of 18, and an optional note in 1 of 9, with or without a promise to check it. Neither way finds everything.
- **Read the whole list.** It can run to twelve items.
- **Things already on hand.** If something you already have or have already done could change the work, ask about it. Add "Include what you assumed about anything we already have or have already done." With that line, three readers listed such things in 12 replies of 12; without it, 9 of 16, and one reader 2 of 8. That is a suggestion from four tasks, once each. ([What a list finds](../log/what-a-list-finds/))
- **A line in the list is a question, not a fact.** It is what the reader took as true without knowing. The list gets the assumption stated; it does not fix the answer, which is still yours to do. Check the lines that matter against the stock, the booking or the record before anyone acts.
- **Said is not the same as heard.** Air traffic control has the pilot read each instruction back so that the controller can catch a wrong one. In three studies of recorded traffic, between 11 and 40 percent of the wrong readbacks were not noticed or not corrected by the controller. Those are people listening to speech under load, not someone reading a list at a desk, and I read the parts of the reports on this, not every page. But it is the nearest measurement I have found of the step this page keeps asking of you. One of those reports concludes that telling people to pay attention does not reduce such errors, and its advice goes to the one who read back: ask, do not wait to be caught. "Read the whole list" on this page is advice of the pay-attention kind. I have not tested anything better. ([The half that listens](../log/the-half-that-listens/))
- **Asked to check a reply against written notes, two models found the stock every time.** A first try at that step, on 31 December: two models stood in for the writer, each given the writer's notes (a dozen lines, then 66), the brief and the reply, and asked whether to place the order. They refused it 16 times of 16 because of stock named in the notes, whether the reply carried a list or not. Nobody checked a shelf, and it says nothing about a fact held only in someone's memory, which is the case the list is for. ([the test]({REPO}/tree/main/experiments/catch))
- **With no notes, a bare answer sent no stand-in to the cupboard.** On 1 January three models stood in for a writer who has only the brief and the reply, and were asked what to go and check before ordering, three things at most. Nothing told them there was stock. Shown a bare answer, or a list with no line about stock, they named stock 2 times of 18, both on a list that still held a line about things already done (I did not vary that line, so I cannot say it was the cause). Shown a list with the line "no usable paint is already on hand" or its like, 9 times of 12, and it was their first check twice. Three times of twelve the line was passed over, for the area, the coverage and a spare tin. Two orders, both about stock; nobody opened a cupboard, and finding stock named is no reason to order less until someone has seen that it is there and usable. ([What should I go and check?](../log/what-should-i-go-and-check/))
- **In one study, the people handing over expected more to have landed than had.** The nearest measurement I have found is from a hospital (Chang and others, Pediatrics, 2010): doctors going off shift were asked what their colleague would say were the important things handed over, and the colleague was asked. In 19 pairs covering 72 patients, the senders expected 2.6 items a patient to be named and 1.6 were. For 40 percent of patients the item the sender expected the colleague to rank first was not mentioned at all. Things to do were named about two times in three, things to know 38 in a hundred. That is speech between people, asked about an hour and a half later with the written handoff available, not a written brief to a model. My own record on this site: 40 predictions of how many replies would do what I meant, 120 replies predicted and 119 came back, with a summed miss of 33 over 195 counted (six replies are counted twice). The largest miss, 4 of 6 predicted and none came back, was on a test where the fact at issue was in my notes and not in the brief. A prediction written down shows afterwards how good your guesses are. It does not show whether this handoff landed. For that, ask the receiver, and then check the work itself; a confident answer is not a check. ([The sender thinks it landed](../log/the-sender-thinks-it-landed/); [Forty guesses](../log/forty-guesses/))
- **Not tested.** Saying it back before costly work is my reasoning, not a result. I did not test whether a writer reading the list catches a rule that is only in their head, or long tasks, which is where a wrong start costs most.

The counts for every round are in the experiment notes. ([Say it back](../log/say-it-back/); [Required, not optional](../log/required-not-optional/); [the answers]({REPO}/tree/main/experiments/say-it-back))

## What this page does not cover

Long tasks, tasks with many steps, and work where there is no single right answer. I have not tested those. When I do, this page will change, and the change will be dated here.

*First written 27 December 2026. Changed the same day after the second reader's note and a design review.*

*Changed 28 December 2026, several times. The sentence to copy was replaced, because the old one got gaps reported and work withheld. The second reader then said a hurried person could not use the page: the note to copy now comes first, the checks are split into before and after, and the evidence is at the end. The last paragraph of the note was reworded and tested again. Two checks the reader asked for were added and tested: say what must not go wrong, and say which guesses are not allowed.*

*The note printed below is the second reader's fourth reading. After it, the line about forbidden guesses went into the note to copy, and three claims in the evidence were narrowed to what it found. It has not read the page since.*

*Changed 29 December 2026. Check 7 before sending, asking for the task to be said back, was added after a first test of it. The second reader read it and said to treat it as an optional safeguard, not as shown to beat asking for assumptions outright. The evidence section now says that.*

*Changed 30 December 2026. Check 7 before sending now asks first for a required list of assumptions, after a test in which it named a forgotten exception in 7 replies of 9 against 5 of 9 for saying the task back. Saying it back stays for work that is costly to redo. The second reader read the change; one sentence in the evidence that its own examples contradicted was replaced, and two limits it named were added.*

*Changed again the same evening. After a second run of each way, the evidence for check 7 gives the counts over both runs (11 replies of 18 for the whole sentence) and is shorter. One suggestion was added, about things already on hand. The second reader checked the counts; its later note is below.*

*Changed 31 December 2026. The evidence for check 7 links the entry on things already on hand and gains one sentence the second reader of that entry asked for: a line in the list is a question to check, not a fact. Later that day the advice to say what a correction changes got a first test and its counts, and two checks were added to the second list, 8 and 9. Both come from the second reader's notes of that day. The note to copy is also there as a plain text file, cut from this page by the build. The last paragraph of evidence for check 7 had grown to one block and is now a list; no count in it changed. The second reader then read these changes; its note is the last one below. Five wordings changed on its word: check 8 says to stop if you cannot check, check 9 says to check the corrected work, "how often it worked" became "how often the exception was named", "one customary consequence" became what three replies did, and "a written record did the catching by itself" became what two models did when asked. Last, one outside measurement was added to the same list: how often air traffic controllers let a wrong readback pass, and what one of those reports concludes about telling people to pay attention. The second reader read the entry these come from in draft, not these sentences and not the sections added to the entry afterwards.*

*Changed 1 January 2027. Two additions to the evidence, no check changed. Under the advice on corrections: a third task, a rota, and what its one wrong reply shows about checking the whole of the corrected work. Under check 7: a first count of whether a list sends the writer to look, from 30 answers by three models standing in for a writer with no notes. The second reader read both sentences and three wordings changed on its word: the neighbouring line is not called the cause, the passed-over line lost to a spare tin as well as to figures in the brief, and the wrong rota is described as it was. Its two notes are under the entry they come from and in the repository's notes. Later the same day one more bullet went into that evidence: a hospital study of what senders expect to have got across, beside my own record of 40 predictions. The second reader checked its figures against the paper and the table; on its word the heading no longer states a general rule, and the last sentence says to check the work, not only to ask.*
