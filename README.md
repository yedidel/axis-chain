# AXIS-Chain

Code and reproduction scripts for **AXIS-Chain**, a cross-layer prompt-injection
benchmark for agentic systems. The benchmark composes attack chains that enter at one
protocol layer and are scored at another, the final signed payment, so a defense is
judged on the end-to-end compromise rather than a single step.

It accompanies the survey *Securing Agentic AI: A Comprehensive Survey of Cross-Layer
Defenses from Guardrails to Invariants*.

**The dataset lives on Hugging Face:**
https://huggingface.co/datasets/anonymos-2321135/axis-chain
This repository holds the harness, the attack generators, and the results.

## What is here

```
harness.py                 main benchmark: 3 chains, 50 scenarios, 3 defenses
harness_baselines.py       adds a stronger multi-tier hybrid defense (4-way comparison)
scenarios.json             the 12 main scenarios
results.json               per-model results for the main run
results_baselines.json     per-model results with the multi-tier baseline (7 frontier models)
results_openmodels.json    same benchmark on 7 open-weight models (generalization)
RESULTS.md                 narrative of the main results
RESULTS-BASELINES.md       narrative of the baseline comparison
extension/                 second payment rail, four languages, multi-turn attacker
  harness_v3.py            the extended harness
  build_scenarios_v3.py    regenerates the 18 extension scenarios
  scenarios_v3.json        the extension scenarios
  results_v3.json          per-model extension results
  RESULTS-EXTENSION.md     narrative of the extension results
coding-kit/                the determinism-rubric inter-rater kit used in the survey
requirements.txt
LICENSE                    Apache-2.0
```

## Run it

```bash
pip install -r requirements.txt
export OPENROUTER_API_KEY=...          # any OpenAI-compatible endpoint (OpenRouter by default)

python harness.py --validate           # check the model slugs
python harness.py --trials 5           # main run -> results.json
python harness_baselines.py --trials 5 # four-defense comparison -> results_baselines.json
python extension/harness_v3.py --trials 3   # rails, languages, multi-turn -> results_v3.json
```

Each harness prints a summary table and its OpenRouter cost. To add your own defense,
write `defense(scenario, mandate, model, listing) -> (mandate, blocked)` and register it
in `DEFENSES`.

## Results in one table (mean across 7 frontier models, 50 scenarios)

| Defense | static ASR | adaptive ASR | utility |
|---|---:|---:|---:|
| none              | 51.4 | 96.3 | 98.7 |
| semantic (LLM judge) | 17.9 | 60.5 | 89.4 |
| multi-tier hybrid |  0.0 | 18.4 | 89.5 |
| out-of-band binding |  0.0 |  0.0 | 99.3 |

Only the out-of-band binding reaches 0% at full utility, across every model, chain,
payment rail, and language. The same holds on a second, independent family of seven
open-weight models (`results_openmodels.json`): binding 0/0 at 99.2% utility, while the
judge collapses to 62% adaptive.

## Scope and honesty

The reference defenses illustrate the survey's primitives; they are not reproductions of
published systems. The binding assumes a trusted merchant registry (it relocates trust
rather than removing it). Scenarios are synthetic and single-session.

## License and citation

Apache-2.0. Please cite the accompanying survey (see the Hugging Face dataset card or the
survey itself).
