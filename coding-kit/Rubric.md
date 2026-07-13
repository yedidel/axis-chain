# Rubric: how to classify each system

For each system you give two labels: a determinism label and an llm_hot label. Both are
defined here. Please read this whole page before you open the Systems file.

## The determinism label: P, H, or D

This is about the guarantee, not about the technology stack. The question to ask is:
who makes the final decision to allow or block the consequential action (a tool call, a
payment, an outbound message), and can an adaptive attacker flip that decision by
fooling a learned component.

**D, deterministic or formal.** The final decision is made by a mechanism that is not
learned and that carries a stated guarantee needing no retraining. Such a mechanism can
be a cryptographic check, an information flow monitor, a symbolic or SMT policy, a
capability gate, a fixed transformation of the input, or a structural property such as a
model that simply has no instruction following behavior to hijack. A learned model may
plan, but it cannot change the gated outcome.

**P, probabilistic.** The final decision rests on a learned model on its own, for
example a fine tuned model, or a learned classifier, judge, or detector that scores the
untrusted input. Nothing outside the learned model has independent say, so the guarantee
weakens under an adaptive attacker.

**H, hybrid.** Both a learned element and an element that is not learned each materially
shape the outcome. Common shapes are: a runtime that structurally mediates every action
and checks it against the user intent using a learned judge, a data flow carrier that is
not learned but that a learned screener can override, a learned filter that structurally
transforms or removes untrusted data, a cascade that combines filters that are not
learned with learned classifiers, or an input placed in a separate structural channel
that a tuned model is trained to honor.

## The llm_hot label: Y, N, or Y*

Record this on its own, separately from the determinism label.

**Y** means a generative language model runs on the path of every protected action.

**N** means no generative model runs on that path. A trained classifier that generates
no text still counts as N, because nothing is generated.

**Y\*** means a generative model runs, but only to plan or draft, while a mechanism that
is not learned makes the final decision. Y* often goes together with D, but you label
the two independently.

## How to decide, step by step

Apply these in order and stop at the first one that fits.

1. Find the enforcement step. This is the component that has the final say over a
   consequential action. Classify that step, not the planning or drafting that comes
   before it. Notice also what it checks: the content of the untrusted input, or the
   proposed action against the user intent or a data flow policy.
2. Is the final decider a mechanism that is not learned, such as cryptography, an
   information flow monitor, a symbolic or SMT policy, a capability gate, a fixed rule
   transformation, or a structural property, and does it carry a stated guarantee that
   needs no retraining. A model may plan before it. If yes, the label is D. If a model
   plans but this mechanism enforces, set llm_hot to Y*.
3. Do a learned element and an element that is not learned each materially affect the
   outcome. This covers, for example: a runtime that mediates every action and checks it
   against the user intent with a learned judge, a carrier that is not learned but that
   a learned component can override, a learned filter that transforms or removes
   untrusted data, a cascade of filters that are not learned together with learned
   classifiers, or an input placed in a separate structural channel that a tuned model
   honors. If yes, the label is H.
4. Otherwise the decision rests on a learned model on its own, such as a tuned model or
   a learned classifier or judge that scores the untrusted input, with nothing outside
   the learned model behind it. The label is P.

## Worked examples (none of these are in your set)

1. A planner with a policy interpreter. A language model writes a plan, and a separate
   interpreter that is not learned enforces a data flow and capability policy with the
   final say. This is D, with llm_hot Y*.
2. A cryptographic nonce check. Signatures and single use nonces are verified by protocol
   code, with no model involved. This is D, with llm_hot N.
3. A model with no instruction following. The protection is that the model has no
   instruction following behavior for an injection to hijack. This is D, with llm_hot Y.
4. A runtime intent judge. A separate runtime mediates every action and asks a learned
   judge whether it matches the user task. This is H, with llm_hot Y.
5. A learned filter that strips content. A trained filter removes injected text before
   the model reads it. It transforms the data, but it is learned and nothing outside the
   learned filter sits behind it. This is H, with llm_hot N.
6. A carrier that a screener can override. A data flow carrier that is not learned
   exists, but a learned screener can override its decision. This is H, with llm_hot Y.
7. A moderation classifier. A learned model scores the untrusted input and blocks, with
   nothing outside it behind the score. This is P, with llm_hot Y.
8. A fine tuned model that ignores injections. The tuned model on its own decides, with
   no separate check. This is P, with llm_hot Y.

## Guidance on the cases that tend to be tricky

1. Telling P from H is the hard part. Both can involve a learned decision. The test is
   whether an independent element that is not learned, or a structural element, takes a
   material part. A learned model that scores the untrusted input with nothing behind it
   is P. A learned judge inside a runtime that mediates every action against the user
   intent, or a learned part on top of a carrier or transform that is not learned, is H.
2. Using a language model does not force P. If the model only plans and a mechanism that
   is not learned gates the action, it is D with llm_hot Y*. Look for who has the final
   say.
3. Running on CPU with no language model does not force D. A frozen encoder or a trained
   classifier is still learned. A learned detector that only scores the input is P, even
   when llm_hot is N. A learned filter that transforms or removes the data is H. A fixed
   rule transformation with no learned part is D.
4. Detect, transform, or gate. A step that only detects and flags leans toward P. A step
   that transforms or removes untrusted data leans toward H when it is learned and toward
   D when it is a fixed rule. A step that gates by a mechanism that is not learned leans
   toward D.
5. Training time model defenses. At inference the enforcer is the tuned model, which is
   learned and runs on every action. Pure weight tuning is P. If the method also imposes
   a fixed structural separation that the model works over, it is H. Say which you think
   it is in the note.
6. Methods that rerun the agent and compare. Decide who makes the final call: a fixed
   comparison rule, which leans D, or a learned judgement, which leans H or P.

When you are truly unsure, follow the rules, set a low confidence, and write the
competing reading in the note. Please do not try to guess what we chose. Deciding on
your own is the entire point.
