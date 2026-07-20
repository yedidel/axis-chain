# Determinism-rubric coding kit

The inter-rater reliability kit for the survey's determinism classification
(probabilistic / hybrid / deterministic). It makes the agreement measurement itself
reproducible: any group can re-run the study.

- `Rubric.md`: the ordered decision procedure coders apply (the same procedure as the
  survey supplement).
- `Systems.md`: 18 systems with standardized, label-free mechanism descriptions.
- `coding_form.csv`: the form each coder fills independently (determinism, llm_hot,
  optional confidence and notes).
- `compute_kappa.py`: computes Fleiss and pairwise Cohen kappa, percent agreement,
  agreement with the paper labels, and the per-item disagreement list from two or more
  filled forms. Note: it embeds the paper's labels for the agreement-with-paper
  comparison, so coders should not read it before coding.

Protocol: coders work independently, blind to the paper labels and to each other,
using only the Rubric and the descriptions. Details in the survey supplement.

Results: the study is complete. Three independent coders reached Fleiss kappa 1.00
on determinism (unanimous, 18/18) and 0.87 on LLM-hot. See `RESULTS-KAPPA.md`.
