# Experiments Module Memory

## Purpose

Build an evidence chain that tests the paper’s central claim, mechanism, scope, and practical relevance.

## Cross-venue base

1. Convert contribution claims into explicit research questions or validation objectives.
2. Define datasets, splits, baselines, metrics, implementation details, and fairness conditions before interpreting results.
3. Lead with the main comparison that tests the central performance claim.
4. Use ablations to test mechanisms, not merely show that removing parameters hurts.
5. Add diagnostic analyses that directly test the proposed explanation.
6. Test robustness or generality only across dimensions for which the paper makes claims.
7. Treat hyperparameters and secondary benefits as supporting evidence.
8. Report meaningful negative or mixed findings when they bound the claim.

Write results around observations and explanations. Avoid reading tables cell by cell. Every strong causal explanation must be supported by a designed comparison or marked as a hypothesis.

## Claim-evidence map

For every headline claim, record:

```text
Claim → experiment → comparison → metric → expected discriminating result → observed result → boundary
```

Flag claims with no evidence and experiments with no role in the story.

## Initial evidence

The user-provided SIGIR exemplar supports a single-example evidence ladder: overall and target-group comparison, component ablation, hyperparameter analysis, group analysis, representation visualization, additional backbones, and a secondary diversity analysis. Its most reusable lesson is that diagnostic and group experiments should validate the stated mechanism and target problem, while secondary analyses remain subordinate.
