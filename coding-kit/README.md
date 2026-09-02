# Determinism-rubric replication kit

This directory provides reusable materials for independently evaluating the survey's
determinism classification (probabilistic / hybrid / deterministic). The final survey
does not report an inter-rater agreement coefficient. An earlier pilot used
author-prepared system summaries rather than independent fact extraction from the
original papers, so its completed forms and headline coefficients are not released as
validation evidence for the final classification.

- `Rubric.md`: the ordered decision procedure coders apply (the same procedure as the
  survey supplement).
- `Systems.md`: 18 standardized, label-free mechanism descriptions that may be used
  for rubric training or a preliminary calibration exercise, but not as a substitute
  for reading the cited source papers.
- `coding_form.csv`: the form each coder fills independently (determinism, llm_hot,
  optional confidence and notes).
- `compute_kappa.py`: a generic utility for computing Fleiss and pairwise Cohen kappa,
  percent agreement, agreement with the paper labels, and a per-item disagreement list
  from two or more independently completed forms. It embeds the paper's labels for the
  agreement-with-paper comparison, so coders must not inspect it before coding.

For a publishable validation study, coders should work independently, remain blind to
the authors' labels and to one another, and extract the relevant mechanism and final
enforcement authority directly from each original paper. The standardized descriptions
can be used only for training or rubric calibration. Any future results should report
the sampling rule, coder instructions, disagreements, adjudication procedure, and raw
anonymized labels.
