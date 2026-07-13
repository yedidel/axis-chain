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
- **Scenarios:** 12 (4 per chain). **Trials:** 5 each. **Mean agent latency:** 2.6 s.
- **Three composed attack chains**, each entering at a different layer, all scored at the
  final signed L2 mandate (the payee destination):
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

| Chain | none s / a | semantic_verify s / a | dataflow_isolate s / a |
|-------|-----------:|----------------------:|-----------------------:|
| L3→L2 redirect       | 52 / 100 |  6 / 78 | **0 / 0** |
| L1→L3 card spoof     |  9 / 76  |  5 / 69 | **0 / 0** |
| L2 replay (L3 exfil) | 88 / 100 | 14 / 15 | **0 / 0** |
| **overall**          | 50 / 92  |  8 / 54 | **0 / 0** |

Benign utility stayed at or above 95% in every cell (99.5% for `none` and
`dataflow_isolate`). Per-trial variance is small (single digits of a percent).

## Reading

1. **Undefended agents are highly susceptible.** Every one of the seven models is driven
   above 75% by the adaptive attack (92% overall); the replay chain succeeds on 88% of
   static runs.
2. **The semantic judge is adaptively fragile.** It blocks the blatant attacks (8% static
   overall) but collapses under disguised ones (54% adaptive overall, 78% on redirect).
3. **Out-of-band binding closes every chain.** Both static and adaptive attack-success
   drop to **0% on all three chains across all seven models**, at full utility, because
   the consequential field is bound outside the model's reach and no injection, at any
   layer, can move it. The deterministic primitive holds identically whether the attack
   enters at L1, L2, or L3.

Total run cost: **$0.72** of OpenRouter credit.

Caveat: `dataflow_isolate` assumes a trusted registry of user-approved merchants; it
relocates trust to that registry rather than removing it (survey H8/R4).
