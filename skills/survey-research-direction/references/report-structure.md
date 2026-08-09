# Report Structure

Use descriptive question headings tailored to the field. The following is a flexible model, not a mandatory template.

## Opening

State the operational boundary and explain the shift from the predecessor paradigm. Give the reader a reason to care about the new technical formulation without using promotional language.

## Core concept

Introduce the field's central representation, objective, interface, or system abstraction. Explain what problem forces it to exist before discussing variants.

## Standard pipeline

Walk through inputs, transformations, learned components, inference, and outputs. Use a small example or selective formula when it reduces abstraction. Explain each specialist term at the point where it affects the pipeline.

## Research questions and method evolution

Organize sections around questions such as:

- Why is the simplest formulation insufficient?
- Which objectives conflict?
- What changes when the system scales or moves online?
- Which component becomes the bottleneck?

Describe each family as a field-level response to a question. Attach representative citations after explaining the mechanism.

## Experimental conventions

Briefly explain the task, data split, datasets, baselines, and metric meanings. Mention only the conventions needed to interpret claims. Identify incompatible setups that prevent direct comparison.

## Evidence synthesis

Separate:

- findings reproduced or supported across multiple settings;
- promising results supported by limited settings;
- contested assumptions or contradictory evidence;
- questions not measured by current benchmarks.

## Entry points

Explain a small number of consequential unresolved questions and how they arise from the preceding map. Do not attach speculative architectures unless requested in a later idea-mining task.

## Annotated references

List only papers used in the report. For each entry show `时间`, `会议/期刊`, `与本 Survey 相关的动机`, and `核心方法`. Use `arXiv 预印本` when formal publication is unverified. Summarize only the survey-relevant contribution, not every experiment.
