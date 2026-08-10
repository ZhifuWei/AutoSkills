# Method module

Explain why the method follows from the problem and make its computation and optimization traceable.

## Submodules

- **Problem formulation and preliminaries:** define task, data, objective, and only the notation required later. Keep textbook background out.
- **Framework overview:** give the end-to-end data flow, principal components, and their division of labor before local details. Use the hero figure as a reading map.
- **Principal mechanism:** begin each subsection with its local purpose, then give inputs/outputs, intuition, operation, equations, and connection to the next stage.
- **Objective and optimization:** explain what each loss encourages, how objectives interact, and which parameters are optimized; do not merely display a weighted sum.
- **Training and inference:** distinguish stage-specific behavior, frozen/pretrained/trainable quantities, and any difference between offline and online computation.
- **Complexity or implementation discussion:** include only when efficiency, scalability, reproducibility, or deployment is part of the claim.

Present components in causal or data-flow order. Define notation near first use, keep it stable, explain dependencies, and separate central mechanisms from optimization aids and implementation details.

Check whether one concrete example can be traced through the whole pipeline, every loss has an intended behavior, and the ablation plan follows naturally from the method decomposition.
