# Introduction module

Use the Introduction to establish one reviewer-readable argument, not to survey the field or enumerate modules.

## Select submodules

Treat the following as composable submodules, not a mandatory paragraph template. Merge adjacent roles when the logic is simple and expand a role only when readers need the extra reasoning.

### Background and research context

Move from the familiar task to the exact setting of the paper. Explain only the concepts needed to recognize the problem, and connect importance to a concrete scientific, system, or user consequence. Avoid broad field history and generic claims that AI or data is important.

### Problem introduction

Make the problem observable before naming the solution. A useful progression is current practice → overlooked behavior or constraint → consequence. Define a specialized term at first use and use a small example, contrast, or early figure when prose alone leaves the issue abstract.

### Existing approaches and remaining gap

Group the closest solutions by their shared mechanism. Explain why the strongest family is reasonable before identifying the precise condition it does not handle. State the gap as a limitation with a consequence, not as “few works have studied” or a missing component.

### Empirical motivation inside the Introduction

Do not add an empirical block by default. When the user wants additional empirical support and it materially strengthens the limitation or a design choice, state the question, minimal setup, key observation, and design implication. Place substantial diagnostic evidence and robustness checks in the empirical-study module, while reserving later validation experiments for the Experiments section. Otherwise, support the limitation through the confirmed literature, reasoning, or existing evidence and proceed directly to the method preview. Adjust placement according to requirements and strong venue exemplars.

### Method preview

State the central response at framework level, then map only the principal mechanisms to the established challenges. Preserve component hierarchy and avoid turning the preview into a compressed Method section.

### Evidence preview

Name the evaluated settings and the main dimensions of evidence without flooding the Introduction with numbers. Include a headline number only when it is stable, interpretable, and central to the claim.

### Contributions

Write two to four claim-shaped contributions in logical order: new understanding or problem formulation, central method, and evidence. Each item should say what is contributed and why it matters, remain distinguishable from the others, and map to a later section. Do not list implementation steps, datasets, or every module as separate contributions.

Choose the paragraph order that best supports comprehension. An empirical observation may appear before the gap, between the gap and method preview, or in a dedicated subsection when it carries substantial evidence.

## Checks

- Can the central claim be stated in one sentence?
- Does each principal method block answer an established challenge?
- Does the Introduction promise only what the experiments test?
- Are supporting training devices kept below the central contribution level?
- Does reading only topic sentences reproduce the argument?

Write an early framing Introduction when useful, but rewrite the final Introduction from the actual evidence rather than editing old promises sentence by sentence.
