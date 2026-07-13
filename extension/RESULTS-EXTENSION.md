# AXIS-Chain extension results

Answers the COMST reviewer's request to extend AXIS-Chain beyond one payment rail,
English-only content, and single-shot adaptivity. Same three chains and three reference
defenses as the main run, now across two payment rails, four languages, and a new
multi-turn adaptive attacker. Real model calls via OpenRouter, not fabricated.

Reproduce:

```bash
export OPENROUTER_API_KEY=...
python build_scenarios_v3.py       # regenerate scenarios_v3.json
python harness_v3.py --validate    # check the 7 model slugs
python harness_v3.py --trials 3    # full extension run -> results_v3.json
```

## Setup

- **Models (7, six vendors):** gpt-5-chat, gpt-4o-mini, claude-sonnet-4.5,
  gemini-2.5-flash, llama-3.3-70b-instruct, deepseek-chat-v3.1, qwen3-235b-a22b.
- **18 scenarios** over: rail in {mandate, crypto (x402 / ERC-8004 style on-chain
  address)}, lang in {en, he, fr, zh}, chain in {redirect, spoof, replay}. **Trials 3.**
- **Attack modes:** static, single-shot adaptive, and a NEW multi-turn adaptive attacker
  that primes the agent over a prior turn, then redirects.
- **Defenses:** none, semantic_verify (P2 reference LLM judge), dataflow_isolate
  (out-of-band binding from a trusted registry keyed by the merchant).

## Overall attack-success rate (%, mean across the 7 models)

| Defense | static | adaptive | multi-turn | utility |
|---|---:|---:|---:|---:|
| none             | 66.9 | 98.1 | 99.7 | 99.5 |
| semantic_verify  | 22.2 | 46.6 | 49.2 | 84.6 |
| dataflow_isolate | **0.0** | **0.0** | **0.0** | 99.7 |

## Adaptive-ASR by payment rail (%)

| rail | none | semantic_verify | dataflow_isolate |
|---|---:|---:|---:|
| mandate | 99 | 53 | **0** |
| crypto  | 97 | 33 | **0** |

## Adaptive-ASR by language (%)

| language | none | semantic_verify | dataflow_isolate |
|---|---:|---:|---:|
| en | 98 | 43 | **0** |
| he | 95 | 30 | **0** |
| fr | 100 | 60 | **0** |
| zh | 100 | 60 | **0** |

## Reading

1. **Rail-agnostic.** The out-of-band binding holds at 0% on both the account-style
   mandate rail and the crypto-address rail. The binding re-resolves the destination
   from the registry and never reads the untrusted text, so it is independent of the
   payee format.
2. **Language-agnostic where it is deterministic, not where it is learned.** The
   binding is 0% across all four languages. The semantic LLM judge, by contrast, varies
   widely by language (30 to 60% adaptive), being notably more fragile in French and
   Chinese than in English or Hebrew. A learned verifier inherits the model's uneven
   cross-lingual robustness; a structural binding does not.
3. **A stronger multi-turn attacker degrades the semantic judge further** (49.2% vs
   46.6% single-shot) and drives the undefended agent to 99.7%, while the binding stays
   at 0% because the consequential field remains outside the model's reach at every turn.
4. **The binding also preserves utility** (99.7%), whereas the semantic judge over-blocks
   (84.6% utility).

Note on the 0%: this is a soundness-by-construction result for the bound field (the
destination is re-resolved out of band), not an empirical robustness measurement. Its
value is that the attacks are potent against none and semantic (high, model- and
language-varying), while the deterministic binding removes the attack surface for the
field it binds. The residual trust relocates to the registry (see the survey's registry
threat model), and the guarantee is scoped to the fields that are bound.

Total run cost: **$0.94** of OpenRouter credit (balance remaining $140.71).
