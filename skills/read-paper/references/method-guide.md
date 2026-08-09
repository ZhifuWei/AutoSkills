# Method Explanation Guide

## Start from the whole method

Before naming individual modules, explain:

- what enters the method;
- what transformations happen and in what order;
- what each stage passes to the next;
- what the final output is;
- where training or optimization occurs.

The reader should be able to retell the pipeline before encountering implementation details.

## Use examples carefully

When the abstract pipeline is difficult to follow, add one small running example. Keep it structurally faithful but simple enough to trace through the complete method.

Explicitly label it as an explanatory example when it is not reported by the paper. Never present invented values, datasets, or results as paper evidence.

## Explain modules in dependency order

For each important module, cover only what helps understanding:

1. its input;
2. the operation it performs;
3. why that operation is needed;
4. its output and destination;
5. how it differs from the most relevant prior approach, if central to the novelty.

Use prose transitions to make dependencies explicit. Avoid a sequence of isolated mini-summaries.

## Include essential formulas

Include a formula when it defines the central mechanism, objective, update rule, or evaluation quantity. Omit routine formulas that do not improve the reader's mental model.

For every included formula:

- preserve the original mathematical meaning;
- define the important symbols close to the formula;
- explain what the computation does in plain language;
- connect the formula to the relevant module and workflow stage;
- identify approximations or simplified notation.

Do not dump formulas without interpretation. Do not invent a formalization merely because the paper describes a process informally.

## Calibrate detail

Prefer enough detail for a graduate student in AI to understand and discuss the approach without reading every implementation detail. Expand further when the user asks about derivations, architecture, training, or code.
