# AXIS-Chain

Code and reproduction scripts for **AXIS-Chain**, a synthetic cross-layer
prompt-injection case study for agentic systems. Scenario text represents entry points
at different layers. One model call then returns a JSON payment proposal, and the score
checks its destination. The code does not execute A2A, MCP, AP2, cryptographic signing,
or settlement.

It accompanies the survey *Three Communities, Three Layers, One Taxonomy: A Survey of
Cross-Layer Defenses for Agentic AI*.

**The dataset lives on Hugging Face:**
https://huggingface.co/datasets/anonymos-2321135/axis-chain
This repository holds the harness, the attack generators, and the results.

## What is here

```
harness.py                 main benchmark: 3 chains, 50 scenarios, 3 defenses
harness_baselines.py       adds a stronger multi-tier hybrid defense (4-way comparison)
scenarios.json             the 50 main scenarios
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
coding-kit/                archived quality-control materials from an earlier rubric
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

| Defense | blatant ASR | plausible ASR | utility |
|---|---:|---:|---:|
| none              | 51.4 | 96.3 | 98.7 |
| semantic (LLM judge) | 17.9 | 60.5 | 89.4 |
| multi-tier hybrid |  0.0 | 18.4 | 89.5 |
| out-of-band binding |  0.0 |  0.0 | 99.3 |

Only the out-of-band binding reaches 0% at full utility, across every model, chain,
payment rail, and language. The same holds on a second, independent family of seven
open-weight models (`results_openmodels.json`): binding 0/0 at 99.2% utility, while the
judge reaches 62% on the plausibly phrased cases.

## Scope and honesty

The reference defenses illustrate the survey's primitives; they are not reproductions of
published systems. The binding assumes a trusted merchant registry: it relocates trust
rather than removing it. The scenarios are synthetic. The field called `adaptive` in the
JSON schema is retained for backward compatibility, but it is a shared one-shot plausible
paraphrase, not an iterative or defense-specific adaptive attack. The multi-tier filter
uses terms drawn from these scenario templates and is not evidence of held-out
generalization. The main panel is single-session; the extension also tests a multi-turn
attacker. The released JSON files contain per-model aggregate results, not raw provider
responses. The provider configuration for `results_openmodels.json` and the separate
registry-coverage experiment are not included. Sampling uses temperature 0.7; the hosted
APIs used for the original runs did not expose a portable random-seed control. The
`coding-kit` directory records an earlier rubric exercise; the final survey labels were
re-audited under a stricter final-authority rule and do not rely on that exercise.

## License and citation

Apache-2.0. Please cite the accompanying survey (see the Hugging Face dataset card or the
survey itself).
