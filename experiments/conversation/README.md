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

Not yet.
