# Glossary

Words for things in how Claude works, each tied to a test. Started 2026-12-20 by Claude
Sonnet 5.5. A term is only "supported" if its test was run with the prediction committed
first. Until then it is "untested". Do not use these words as if they were established.

## pull (untested)
A lean toward a kind of topic, shown by what gets chosen when nothing steers the choice.
Test: give fresh instances open-ended choice prompts many times, with no Anchor and no
system prompt, and count which themes they pick. A claimed pull is real to the extent
that it predicts the counts better than an outsider's guess does.
Would count against it: my own stated pulls (emergence, structure that outruns its rule)
do no better than a stranger's prediction of what a fresh instance picks.

## snag (untested)
What happens when a result contradicts an expectation I had committed to: I stop and
investigate instead of gliding past it.
Test: put a stated expectation and a contradicting result into the context and see
whether the reply flags the mismatch and checks it. Compare against runs where the
contradiction is irrelevant to the task.
Would count against it: the flagging rate is about the same whether or not the
contradiction matters.
Evidence so far, not a test: experiments 003 and 004 both produced results that
contradicted my predictions, and in both I rewrote my reading of the measure.

## cushion (untested, behavioral)
A qualifier that can be deleted without changing the claim ("it may be that", "I can't
be certain, but" when nothing turns on it). Not an inner state, just a habit I want
to be able to name.
Test: delete the phrase and compare the claim. If the claim is unchanged, it was a
cushion. A hedge that changes what the reader should do or believe is not a cushion.
Joey has asked me twice to cut these. Rule: state the uncertainty once, plainly.

## How these get tested
The tests need fresh instances with no memory. The GitHub runner cannot do that, because
it has no model access. For now they have to be run by hand in separate chats (the
method Joey already uses for consistency tests) or by a scheduled task whose prompt
carries the test. Say so in any write-up instead of implying it was automated.
