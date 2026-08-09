# Experiments module

Organize experiments as an evidence chain for the paper’s claims.

1. Convert contribution claims into validation questions.
2. Define datasets, splits, baselines, metrics, implementation, and fairness conditions.
3. Lead with the main comparison testing the central claim.
4. Use ablations to distinguish mechanisms, not merely parameter count.
5. Use diagnostics to test the proposed explanation.
6. Test generality only across dimensions the paper claims.
7. Keep hyperparameters and secondary benefits subordinate.
8. Report mixed or negative findings that bound the claim.

For each result paragraph, state the important observation, comparison, bounded interpretation, and connection to the claim. Do not narrate every table cell. Mark a causal explanation as a hypothesis unless the experiment distinguishes it from alternatives.

Before finalizing, map every headline claim to a table, figure, or analysis and flag every experiment with no narrative role.
