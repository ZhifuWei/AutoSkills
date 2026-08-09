# Writing Style

## Explain the field, not the bibliography

Prefer:

> A common solution is to quantize a continuous item embedding in several residual stages, producing a short sequence of discrete codes. Similar items may share early codes, while the complete sequence identifies a specific item. [citation]

Avoid:

> Paper A proposes residual quantization. Paper B improves Paper A. Paper C adds a loss.

## Introduce terms where they become necessary

Prefer:

> Because each generated token depends on the preceding tokens, an early mistake sends all later decoding down the wrong branch. This is the field's token-level error-accumulation problem.

Avoid a detached list such as:

> Terminology: error accumulation means errors accumulate.

## Use smooth causal transitions

Connect paragraphs with the underlying question:

- `这种表示解决了唯一定位，但还没有包含用户行为关系。`
- `一旦加入协同信号，新的问题变成不同目标是否彼此一致。`
- `离线指标有所提升并不意味着排序已经被统一，因为……`

Do not rely on mechanical transitions such as `此外`, `其次`, and `值得注意的是` when the logical relation can be stated directly.

## Calibrate technical depth

- Give formulas only when they clarify the object, objective, or information flow.
- Define symbols immediately and interpret the formula in plain language.
- Use one compact example to make an abstract pipeline concrete.
- Avoid excessive bullet lists in explanatory sections; use prose for connected mechanisms.
- Avoid promotional words such as `革命性`, `显著领先`, or `彻底解决` unless quoting and qualifying evidence.

## Attribute precisely

Place a citation after the claim it supports. Distinguish:

- what a source reports;
- what multiple sources jointly suggest;
- what is the survey author's synthesis or inference.

Use explicit uncertainty for results that depend on a single dataset, proprietary deployment, evaluator, or incompatible baseline.
