# Inter-Rater Reliability Results

The study described in the paper was completed with three coders independent of the
authors, each coding the same stratified eighteen-system subset with the rubric,
system descriptions, and coding form in this kit.

## Headline results

| Label | Fleiss' kappa (3 coders) | Unanimous items | Agreement with paper labels |
|---|---|---|---|
| Determinism (P/H/D) | **1.00** | 18/18 | 18/18 |
| LLM-hot (Y/N/Y*) | **0.87** | 16/18 | 15/18 |

- Determinism, the survey's primary axis, was unanimous across all three coders on
  every system, and matched the paper's published label on every system.
- The residual LLM-hot disagreements are confined to two boundary judgments: whether
  an LLM-based detector counts as on-path, and whether a planning-only model earns
  the asterisk. Neither touches the determinism label.

## Reproducing the numbers

The three completed coding forms are included in this folder, anonymized
(`coder1.csv`, `coder2.csv`, `coder3.csv`: coder identities and free-text notes
removed, label columns intact). Run:

```
python compute_kappa.py coder1.csv coder2.csv coder3.csv
```

The script reports Fleiss' kappa, pairwise Cohen's kappa, percent agreement, and the
per-item disagreement list, using only what the CSV files contain. Running it on the
included forms reproduces the headline numbers above exactly.
