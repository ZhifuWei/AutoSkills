# Method Module Memory

## Purpose

Explain why the method follows from the paper’s central problem and make the full computation, optimization, and inference process reproducible.

## Cross-venue base

1. Begin with a framework-level overview connected to the narrative contract.
2. Introduce components in causal or data-flow order.
3. Start each principal subsection with the local limitation it solves.
4. Explain inputs, outputs, and intuition before or beside formal equations.
5. Define symbols near first use and maintain one meaning per symbol.
6. Distinguish fixed, pretrained, trainable, and generated quantities.
7. Explain how components interact; do not leave them as independent blocks.
8. Separate the central mechanism from optimization aids and implementation details.
9. Close with training, inference, complexity, or comparison when relevant.

## Quality checks

- Can a reader trace one example through the complete pipeline?
- Does every principal component answer a challenge stated earlier?
- Are equations adding precision rather than restating prose?
- Are losses connected to the behaviors they are intended to induce?
- Can the ablation plan be derived from the method decomposition?

## Initial evidence

The user-provided SIGIR exemplar supports a single-example pattern of one overview figure, stable colors for representation types, explicit frozen/trainable markers, problem-led subsections, and a training/inference closure. These are candidates for broader method-module knowledge, not universal requirements.
