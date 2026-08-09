# Method Ideas

## Start from the confirmed thesis

Write the thesis and necessary subproblems before proposing components. Every component must resolve one of those subproblems through the same central mechanism.

## Generate routes, not components

A method route should explain an end-to-end logic:

> input or evidence → central representation or mechanism → decision process → training signal → observable prediction

Alternative routes should differ in central mechanism, not merely backbone choice.

Use these operators to produce routes:

- reverse a method-level assumption;
- shift where or when information enters the system;
- import a structural mechanism from another field;
- design around an untested premise;
- make a contradictory observation distinguish competing explanations;
- add a diagnostic only when it changes learning or decision making.

Use prior methods as mechanism evidence when appropriate. Read `prior-method-transfer.md` before claiming that an existing result supports a new route.

## Prevent local feature piling

For every proposed component, answer:

1. Which necessary subproblem does it solve?
2. What state, variable, or mechanism does it share with the other components?
3. Why can the previous component not solve this role alone?
4. What fails in the central thesis if this component is removed?

Remove a component when its only justification is likely metric improvement, novelty appearance, completeness of a standard pipeline, or reuse of a popular technique.

Warning signs:

- several independent losses with unrelated motivations;
- one module for accuracy, one for robustness, and one for explainability without a shared mechanism;
- a method description that is clearer as a list than as a causal flow;
- contributions that could be published independently under different problem statements;
- each ablation validates a trick but no experiment validates the central thesis.

Multiple components are legitimate when they form a necessary chain. For example, a new context-dependent representation may require a context inference mechanism, a representation constructor, and a matching decoder. Their connection must be inherent, not rhetorical.

## Keep the first paper testable

Separate:

- `Long-term vision`: the broader paradigm change;
- `First-paper claim`: the smallest consequential part that can be falsified;
- `Minimum implementation`: the simplest method that tests that claim;
- `Expansion path`: later components that are unnecessary for the first validation.

Reduce datasets, model scale, or deployment scope before weakening the central question. Prefer decisive controlled experiments over a large benchmark sweep.

## Literature refinement

Search the thesis using different terminology and neighboring fields. For the closest work, compare:

- problem formulation;
- central insight;
- mechanism;
- evidence;
- claimed scope.

Revise method-level collisions without automatically abandoning the story. Abandon or substantially reformulate a story when prior work already establishes the same problem framing, insight, and core mechanism.
