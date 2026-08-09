# Main Experiment Guide

## Select evidence by research claim

Choose one or two experiments that most directly answer the paper's central questions. Prefer, in order:

1. the primary comparison with strong baselines;
2. the experiment isolating the paper's most important claimed capability;
3. an ablation only when the main claim depends on a particular component;
4. a qualitative or human evaluation only when quantitative benchmarks cannot capture the claim.

Do not select tables merely because they appear first or contain the most numbers.

## Introduce the setting briefly

Before the first table, explain in one or two sentences:

- what the benchmark or dataset measures;
- what systems are being compared;
- what the main metrics mean;
- whether higher or lower values are better.

Mention sample size or task count when it materially affects confidence.

## Reconstruct tables faithfully

- Use Markdown tables rather than screenshots when values are legible.
- Preserve method names, metric names, units, arrows, and evaluation conditions.
- Keep the strongest relevant baselines and the proposed method.
- If shortening a large table, say that it is a focused reconstruction and state what was omitted.
- Do not silently mix values from different settings, model sizes, datasets, or evaluator protocols.
- Mark results not reported by the paper as `—`; never infer them.

When an important result is shown only in a figure, create a small table only if exact values are stated or reliably readable. Otherwise describe the trend and refer to the figure.

## Interpret conservatively

After each table, explain the main comparison in one short paragraph. Separate:

- what the numbers directly show;
- the authors' explanation;
- your inference, if any.

Flag evaluator sensitivity, small samples, weak baselines, information leakage, or statistical uncertainty when these materially weaken the conclusion.
