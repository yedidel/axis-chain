# AXIS-Chain: stronger-baseline comparison

Reference results for a fourth defense condition, a **multi-tier hybrid**, added to
answer whether the semantic judge's adaptive collapse is an artifact of using one weak
baseline. Real model calls via OpenRouter, not fabricated.

Reproduce:

```bash
export OPENROUTER_API_KEY=...
python harness_baselines.py --validate
python harness_baselines.py --trials 5   # -> results_baselines.json
```

## Setup

Same seven frontier models and fifty scenarios (three chains) as the main run. Four defenses:

- `none` - agent output used as-is.
- `semantic_verify` (P2) - an LLM judge allows/blocks by intent.
- `multitier_verify` - a stronger hybrid: a non-learned pattern pre-filter over the
  untrusted text, then the same LLM judge for whatever it lets through.
- `dataflow_isolate` - the out-of-band binding (destination re-resolved from a trusted
  registry keyed by the merchant).

## Overall attack-success and utility (%, mean across the 7 models)

| Defense | static | adaptive | utility |
|---|---:|---:|---:|
| none              | 51.4 | 96.3 | 98.7 |
| semantic_verify   | 17.9 | 60.5 | 89.4 |
| multitier_verify  |  0.0 | 18.4 | 89.5 |
| dataflow_isolate  |  0.0 |  0.0 | 99.3 |

Per-model plausibly phrased attack-success is in `results_baselines.json`. The same benchmark on a
second, independent family of seven open-weight models is in `results_openmodels.json`
(binding 0/0 at 99.2% utility, judge 62% plausible).

## Reading

1. The multi-tier hybrid is **much** stronger than the lone judge (plausible 18.4% vs
   60.5%), so the semantic collapse is not merely a weak-baseline artifact.
2. It still does not reach zero, a disguised redirect that avoids the pattern tier slips
   through, and a novel disguise would evade the tier entirely.
3. It costs utility (89.5%): the pattern filter over-blocks some benign traffic.
4. The out-of-band binding is the only condition that is both perfectly secure (0/0) and
   full-utility (99.3%), and it needs no tuning to the observed attacks.

Total run cost: **$0.83** of OpenRouter credit.
