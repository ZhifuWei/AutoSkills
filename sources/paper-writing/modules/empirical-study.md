# Empirical Study Module Memory

## Purpose

Support papers or major sections whose primary contribution is an empirical finding, diagnostic taxonomy, benchmark, behavioral analysis, or systematic characterization rather than a new model.

## Cross-venue base

1. State the phenomenon and why current understanding is insufficient.
2. Define research questions before selecting measurements.
3. Make the unit of analysis, sampling process, controls, and comparison groups explicit.
4. Separate descriptive findings from causal interpretations.
5. Organize the section by research questions or findings, not by the order scripts were run.
6. For each finding, present the setup, observation, robustness check, interpretation, and boundary.
7. Use a taxonomy only when categories are mutually understandable and empirically useful.
8. Connect findings to actionable implications for models, evaluation, systems, or future research.

## Evidence requirements

- Report uncertainty, variance, significance, or repeated-run stability when appropriate.
- Check whether the finding survives alternative metrics, datasets, groups, seeds, or definitions.
- Identify confounders and avoid causal language without an identification strategy.
- Make null and contradictory results visible when they change the conclusion.
- Distinguish exploratory analyses from preregistered or confirmatory tests when relevant.

## Relationship to Experiments

Use `experiments.md` when experiments primarily validate a proposed method. Use this module when empirical findings are themselves the contribution. A method paper may load both only when it contains a substantial diagnostic study; avoid duplicating the same guidance in the manuscript.
