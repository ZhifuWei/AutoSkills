# Prior Method Transfer

## Purpose

Use established methods to make a new route plausible without reproducing an existing contribution. Prior evidence can show that a mechanism is trainable, scalable, measurable, or effective under related conditions; it cannot guarantee the new proposal works.

## Identify the evidence role

For each useful prior work, classify what it supports:

- `Mechanism precedent`: a principle produces a relevant behavior;
- `Feasibility precedent`: the component can be trained or deployed at the needed scale;
- `Measurement precedent`: an evaluation isolates the intended property;
- `Failure precedent`: a known limitation motivates changing the mechanism or conditions.

Prefer primary papers and inspect the actual method and evidence, not only titles or survey summaries.

## Transfer the principle, not the pipeline

Describe the transfer in four parts:

1. `Proven principle`: What causal or operational principle appears to work in the source?
2. `Original role`: What problem, input, output, and objective did it serve?
3. `New role`: Which necessary subproblem in the confirmed story will it now serve?
4. `Non-equivalence`: What changes in its assumptions, information flow, objective, or interaction with other components?

A valid transfer re-derives the mechanism from the new story. It does not copy an architecture and search for a new motivation afterward.

## Reject superficial novelty

Do not accept a route when its novelty is only:

- renaming the same variables;
- applying the same pipeline to a nearby dataset or domain;
- replacing the backbone while preserving the original objective and logic;
- combining two known methods whose roles remain independent;
- adding the confirmed story only as explanatory language around an unchanged method.

Similarity at the component level is acceptable when the overall problem definition and causal role are different. Conversely, cosmetic implementation differences do not rescue a route with the same problem, insight, and mechanism.

## State calibrated support

Use language such as:

> Prior work shows that **mechanism M** can produce **behavior B** under **conditions C**. This supports the feasibility of using M for **new role R**, but the proposed claim still depends on **new assumption A**, which the minimum experiment must test.

Never say a proposal will work merely because a related component worked elsewhere.
