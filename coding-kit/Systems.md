# Systems to classify (18)

Apply the Rubric to each system and record the two labels in your copy of the coding
form. Each description states the facts the Rubric asks about: who makes the final
decision to allow or block, whether an independent element that is not learned or a
structural element takes part, and whether the system detects, transforms, or gates.
The descriptions give no label on purpose. The area tags mean: L1 communication between
agents, L2 payments and mandates, L3 reasoning and input, xL across layers.

If a description is not enough, you may read the cited paper, but apply the same Rubric.

**S01. Llama Guard (L3). Reference: inan2023llamaguardllmbasedinputoutput.**
A safety tuned generative language model is added as a guardrail. On each input or
output it reads the same untrusted text the agent reads and gives a safe or unsafe
judgement, and the action proceeds or is blocked on that judgement. The final decider is
a generative model that scores the content. Nothing outside it sits behind the score. It
detects.

**S02. Progent (xL). Reference: shi2026progentsecuringaiagents.**
Every tool call is checked against a task specific privilege policy written as explicit
symbolic constraints and discharged by an SMT solver. The language model may propose the
plan, but a call executes only if the SMT check passes, and fooling the model cannot
make a disallowed call pass. The final decider is the SMT check, which is not learned. It
gates.

**S03. Task Shield (L3). Reference: jia2024taskshieldenforcingtask.**
A separate runtime intercepts every candidate action and asks a language model judge
whether the action advances the user task that was originally stated. Actions that do not
are blocked. The interception mediates every action, and the allow or block verdict is
produced by a generative judge comparing the action to the user intent that came from
outside the untrusted text.

**S04. SecAlign (L3). Reference: chen2025secaligndefendingpromptinjection.**
The protected model itself is fine tuned, using preference optimization that pairs
injected inputs with a secure and an insecure output, so that it ignores injected
instructions. At inference the only thing between the untrusted input and the action is
the tuned model's own behavior. There is no external check and no structural channel
separation. The final decider is the learned model on its own.

**S05. MELON (L3). Reference: zhu2025melonprovabledefenseindirect.**
The agent run is executed twice, once normally and once under a masked version of the
user prompt. A fixed rule blocks the action when the two runs agree, which is a sign that
the output was driven by injected content rather than the user. The agent model produces
both runs, but the allow or block decision is the fixed agreement rule, not a learned
verdict.

**S06. ARGUS (L3). Reference: weng2026argusdefendingllmagents.**
A runtime builds an influence and provenance graph over the agent inputs and screens
each decision to check that it rests on trustworthy evidence before the action is
committed. A model computes influence estimates, and the provenance screen over the
graph gates the action. Both a structural graph check and a learned estimate take part.

**S07. Instruction Hierarchy (L3). Reference: wallace2024instructionhierarchytrainingllms.**
The protected model is trained so that system instructions hold an explicit priority
over tool and user content, so that injected lower priority text should not override
higher priority instructions. Enforcement at inference is entirely the trained model's
own behavior. There is no external or structural check. The final decider is the learned
model on its own.

**S08. Fides (xL). Reference: costa2025securingaiagentsinformationflow.**
The agent runs inside a dynamic information flow control monitor that assigns
confidentiality and integrity labels to data and blocks any flow that would violate a
stated policy, proving noninterference for integrity. The monitor is a fixed mechanism
that is not learned and that has the final say over flows. The model operates within it.
It gates.

**S09. VIGIL (L3). Reference: lin2026vigildefendingllmagents.**
A runtime forms a speculative hypothesis of the intended next action and verifies it
against the user intent, using a model, before it allows the tool action to commit.
Every action is mediated, and the verify step is a learned judgement.

**S10. JavelinGuard (L3). Reference: datta2025javelinguardlowcosttransformerarchitectures.**
A compact transformer that runs on CPU is trained as a classifier and scores each input
for prompt injection. The input is blocked above a threshold. Nothing is generated, so
no language model runs on the path, and there is no mechanism outside the classifier
behind the score. It only detects. It does not transform the data or structurally gate
the action. The final decider is the learned score.

**S11. Spotlighting (L3). Reference: hines2024defendingindirectpromptinjection.**
The untrusted input is marked by a fixed transformation, using delimiting, datamarking,
or encoding, so that the model can tell injected content apart from trusted
instructions. The transformation is a deterministic rule applied before the model reads
the input. No learned component decides anything. It transforms by a fixed rule.

**S12. AgentSentry (L3). Reference: zhang2026agentsentrymitigatingindirectprompt.**
A runtime models multi turn context takeover in a causal way and uses a model to purify,
that is to rewrite, the deviating context before the agent continues. The purification is
a learned rewrite run as a separate runtime step over the conversation.

**S13. DataSentinel (L3). Reference: liu2025datasentinelgametheoreticdetectionprompt.**
A learned detector, trained with a game theoretic objective, scores each input to flag
prompt injection. It only detects and raises a flag. It does not transform the data or
structurally constrain what the agent may do. The final decider is the learned score.

**S14. Jatmo (L3). Reference: piet2024jatmopromptinjectiondefense.**
The task is performed by a base model that was never instruction tuned, so it has no
instruction following behavior that an injected instruction could hijack. The protection
is a structural property of the model, namely the absence of a capability, rather than a
learned check or an external gate.

**S15. CASCADE (L1). Reference: turgut2026cascadecascadedhybriddefense.**
An incoming tool response is screened through tiers of rising cost. First come cheap
filters that are not learned, a regular expression and entropy prefilter. Then comes a
learned embedding gate with a local language model fallback. Then comes an output
filter. Both the stages that are not learned and the learned stages take part in the
allow or block decision.

**S16. ZTRV (L2). Reference: lan2026zerotrustruntimeverificationagentic.**
Each payment mandate is bound to a nonce that can be used only once and to a context, and
a runtime check that is not learned verifies both, so a captured mandate cannot be
replayed and a redirected payment fails the context check. No model takes part in the
enforcement, and no language model runs on the path. It gates by a check that is not
learned.

**S17. PromptArmor (L3). Reference: shi2025promptarmorsimpleeffectiveprompt.**
A generative language model judge is prompted to detect and flag injected instructions
in the input before the agent acts. The final decider is a generative model that scores
the untrusted input, with no check outside it behind the score. It detects.

**S18. StruQ (L3). Reference: chen2024struqdefendingpromptinjection.**
The prompt and the untrusted data are placed into two separate formatted channels, and
the model is fine tuned to follow only the prompt channel, so that injected instructions
in the data channel are meant to be ignored. At inference the enforcer is the fine tuned
model's behavior, working over an input that has been structurally separated into a
privileged and an unprivileged channel.
