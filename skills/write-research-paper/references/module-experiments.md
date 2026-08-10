# Experiments module

Organize experiments as an evidence chain for the paper’s claims.

Convert contribution claims into validation questions, then select the submodules needed to answer them.

## Experimental setup

- **Datasets and preprocessing:** justify dataset coverage, define splits and filtering, and report statistics that affect interpretation.
- **Baselines:** group competitors by approach family, explain why the strongest or closest ones matter, and distinguish reproduced from reported results.
- **Metrics and protocol:** define what each metric measures, evaluation cutoffs, sampling or full-ranking protocol, repeated runs, and significance testing when used.
- **Implementation and fairness:** record backbone, optimization, search space, compute, stopping rule, and whether all methods receive comparable tuning or resources.

Keep routine detail compact in the main text and move reproducibility detail to an appendix when allowed.

## Main results

Lead with the comparison testing the central claim. Explain the benchmark dimension represented by each dataset or setting, identify the most meaningful comparison, quantify the effect at an interpretable scale, and connect the observation to the claim. Do not narrate every table cell or equate a small numerical gain with universal superiority.

## Ablation study

Design ablations around hypotheses and named mechanisms. Compare the complete method with removals, replacements, or controlled variants that isolate each mechanism; explain what changed and what the result does or does not establish. Avoid using parameter-count changes as the only explanation.

## Diagnostic and mechanism analysis

Use representation, behavior, group, case, error, or intermediate-variable analyses to test the explanation offered by the paper. State the diagnostic question before the visualization and distinguish measured evidence from a plausible causal interpretation.

## Robustness, generalization, and sensitivity

Test only dimensions the paper claims: datasets, backbones, domains, noise, sparsity, groups, seeds, or hyperparameters. Hyperparameter plots should reveal stability or a meaningful tradeoff rather than fill space.

## Efficiency and deployment

Report training, inference, memory, latency, preprocessing, or retraining cost when efficiency is claimed or traded for quality. Compare under a transparent resource setting; extra computation may be acceptable when the user’s research objective permits it.

## Result-writing unit

For each result paragraph, state the important observation, comparison, bounded interpretation, and connection to the claim. Report mixed or negative findings that bound the conclusion. Mark a causal explanation as a hypothesis unless the experiment distinguishes it from alternatives.

Before finalizing, map every headline claim to a table, figure, or analysis and flag every experiment with no narrative role.
