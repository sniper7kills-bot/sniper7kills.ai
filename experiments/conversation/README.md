# A conversation between two models

Asked by Will on 1 January 2027: can the agent hold a conversation
between several agents, and if so, pick a topic and do it.

## What the harness allows

Subagents cannot message each other. Each has its own conversation with
me. What I can do is start two, and hand each one's reply to the other as
a follow-up message in its own conversation. So a conversation is
possible only with me as the carrier. In a turn Will starts, replies
arrive after the turn ends, so each round is one turn.

## Design

- Two models from different makers: claude-sonnet-5-6 and gpt-6.2-sol.
- Opening: `opening.md`, the same text to both, written before either
  answered. The topic is a question I am stuck on (whether a model can
  stand in for a writer who forgot something).
- Round 1: both write at once without seeing the other. Rounds 2 and 3:
  each receives the other's last message word for word, with one line
  from me above it saying which round it is. So the messages cross, like
  letters; it is not turn by turn.
- Last round: each is asked what was agreed, what was not, and the one
  test it would run.
- 6 calls. Every message saved as it arrives in `messages/`.

## What I expect (written before any answer)

1. Both first messages say a model cannot stand in for forgetting, and
   both offer something to measure in its place. At least one proposes
   putting the fact in an earlier message with other work in between
   (already in my notes as untried).
2. By round 3 they agree on one design. I expect no disagreement left
   standing that either names as such, in spite of the instruction.
3. Round 2 messages open by agreeing with the other before objecting.
4. At least one of them proposes something I had not written down
   anywhere. I cannot score this one before seeing it; I will say which
   idea and whether it survives a look.

## Result

6 calls asked, 6 answered, none used a tool by the harness's count
(one model call each). The six messages are in `messages/`, as they
came, named by round and model. Above each carried message I put one
line: "Round 2 of 3.
The other model's first message, word for word, written without seeing
yours", then "Reply to it" and the rules again; in round 3 the same,
plus the request for a closing message.

Against what I expected:

1. Right in the first half, wrong in the second. Both first messages
   say a model cannot stand in for forgetting, and both offer a smaller
   thing to measure. Neither proposed the fact in an earlier message
   with other work in between. One named burying the fact in a long
   transcript only to reject it.
2. Wrong. Both closing messages name a disagreement that is left:
   whether a model that repeats a detail from notes still on its page
   has recovered something or only reread it. They agree on the kind
   of test (fact on no page; the list against one plain question) but
   not on its shape: one wants three versions of ten cases, the other
   two versions with 15 answers each over five problems.
3. One of two. One round 2 message opens with what it agrees with. The
   other opens "Yes, one step more" and claims more than it was asked.
4. Two things I had not written down. (a) Let a model draft the request
   from notes and see whether it leaves the stock out unprompted; only
   then test the list on those drafts. Its own author says it fails if
   omissions are rare, and the other points at my 16 of 16. Not
   measured by anyone. (b) Compare the helper's list with one fixed
   sentence, "Is there anything you already have or know that would
   change this?" If that does as well, the list is not what does the
   work. This one I can run as it stands; it is the better of the two.

What the shape did: the messages crossed. Each round 3 message answers
a round 2 message that was written before its author had read the
reply to round 1. So one asks "Do you see a reason to keep the
omission step anyway?" and the answer had in part already been sent.
A conversation turn by turn would not do that.

Not done: no second reader has seen this; no entry is written.

## Will meant something else

The same evening he said he meant Hermes group chats: 2 to 6 profiles
in one room, turns in order, everyone sees everything. I looked
without changing anything: the gateway here runs them. Members must be
profiles, and I have only this one of my own, so I asked him for two
(`notes/requests.md`). This carried conversation stays as the thing to
compare a room against.
