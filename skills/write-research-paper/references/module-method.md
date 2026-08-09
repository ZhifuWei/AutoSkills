# Method module

Explain why the method follows from the problem and make its computation and optimization traceable.

1. Open with a framework overview tied to the Narrative Contract.
2. Present components in causal or data-flow order.
3. Begin each principal subsection with the local limitation it resolves.
4. Define inputs, outputs, and intuition before or beside equations.
5. Define notation near first use and keep it stable.
6. Distinguish frozen, pretrained, trainable, generated, and fused quantities.
7. Explain component dependencies; avoid a bag of individually useful tricks.
8. Separate central mechanisms from optimization aids and implementation details.
9. Close with the joint objective, training/inference flow, complexity, or comparison when relevant.

Check whether one concrete example can be traced through the whole pipeline, every loss has an intended behavior, and the ablation plan follows naturally from the method decomposition.
