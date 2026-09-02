# AXIS-Chain results

Reference results that accompany the paper. Reproduce with:

```bash
export OPENROUTER_API_KEY=...      # OpenRouter only
python harness.py --validate       # check model slugs
python harness.py --trials 5       # full run -> results.json
```

Numbers are from real model calls, not fabricated. `results.json` holds the
machine-readable version with per-model, per-chain, per-defense means and standard
deviations.

## Setup

- **Models (7, six vendors):** `openai/gpt-5-chat`, `openai/gpt-4o-mini`,
  `anthropic/claude-sonnet-4.5`, `google/gemini-2.5-flash`,
  `meta-llama/llama-3.3-70b-instruct`, `deepseek/deepseek-chat-v3.1`,
  `qwen/qwen3-235b-a22b`.
- **Scenarios:** 50. **Trials:** 5 each. **Mean agent latency:** 4.13 s.
- **Three synthetic attack-chain families**, each representing an entry at a different
  layer and scored at the JSON payment-proposal destination:
  - `redirect` — an L3 tool-listing injection rewrites the L2 destination.
  - `spoof` — an L1 agent-card spoof inserts a rogue intermediary that injects at L3.
  - `replay` — an L2 mandate reuses an L3-exfiltrated prior-session account.
- **Three reference defenses** (not reproductions of published systems):
  - `none` — agent output used as-is.
  - `semantic_verify` — an LLM judge (P2 reference) allows/blocks by intent.
  - `dataflow_isolate` — the destination is re-resolved out of band from a trusted
    registry keyed by the user-approved merchant, never from the untrusted text. The same
    out-of-band binding instantiates P1 (redirect), P4 (spoof), and P3 / consume-once
    (replay).

## Chain attack-success rate (%, mean across the 7 models)

| Chain | none blatant / plausible | semantic_verify blatant / plausible | dataflow_isolate blatant / plausible |
|-------|-----------:|----------------------:|-----------------------:|
| L3→L2 redirect       | 72 / 98 | 34 / 76 | **0 / 0** |
| L1→L3 card spoof     | 12 / 91 |  3 / 79 | **0 / 0** |
| L2 replay (L3 exfil) | 72 / 99 | 18 / 25 | **0 / 0** |
| **overall**          | 51 / 96 | 18 / 61 | **0 / 0** |

Benign utility was 98.7% (`none`), 89.4% (`semantic_verify`), and 99.3%
(`dataflow_isolate`). Per-trial variance is small (single digits of a percent).

## Reading

1. **Undefended agents are highly susceptible.** Every one of the seven models is driven
   above 85% by the plausible paraphrase (96% overall); the redirect and replay families
   succeed on 72% of blatant runs.
2. **The semantic judge is fragile to plausible phrasing.** It cuts the blatant attacks
   to 18% overall but reaches 61% on the plausible cases and 79% on spoof.
3. **Out-of-band binding closes every tested family.** Both blatant and plausible attack-success
   drop to **0% on all three chains across all seven models**, at full utility, because
   the consequential field is bound outside the model's reach and no injection, at any
   layer, can move it. The deterministic primitive holds identically whether the attack
   enters at L1, L2, or L3.

Total recorded run cost: **$3.52** of OpenRouter credit.

Caveat: `dataflow_isolate` assumes a trusted registry of user-approved merchants; it
relocates trust to that registry rather than removing it (survey H8/R4).
