# Story Ideas

## Definition

A story idea is a paper-level thesis about an important problem. It changes how a research object should be understood, formulated, or solved. It can support several connected subproblems and a coherent method family.

Importance is domain-relative. Define it with the user before judging stories. A strong story may pursue a new capability, substantial metric improvement, efficiency, reliability, user experience, controllability, scale, or scientific understanding. None is universally superior.

It is not:

- a component replacement;
- a new loss added to an existing pipeline;
- an unexplained combination of two papers;
- a single ablation promoted into a contribution;
- a benchmark result that merely contradicts one assumption;
- “apply technique X to domain Y” without a new problem structure.

## Climb from observation to story

Use this ladder:

1. `Observation`: What surprising or limiting phenomenon appears?
2. `Local explanation`: Why might the current component produce it?
3. `Paradigm assumption`: What broader assumption makes this limitation recurring?
4. `Consequential problem`: What important ability remains impossible under that assumption?
5. `Research thesis`: What different view could unlock that ability?

Stop if the candidate remains at levels 1 or 2.

Before accepting level 4, ask: consequential according to whose objective, under which field norm, and with what evidence?

Example pattern:

> Observation: a larger semantic encoder adds little performance.
>
> Weak local idea: add a recommendation-alignment loss.
>
> Paradigm assumption: item meaning is encoded independently of the user and context.
>
> Story: recommendation representations should express what an item means in a decision context, rather than its context-free content.

## Story search operators

### Foundational assumption reversal

Identify a premise shared by most of the pipeline, then imagine the research object without it. Reverse assumptions at the problem-definition level, not merely a hyperparameter choice.

### Viewpoint shift

Change one of:

- unit of analysis;
- decision maker or stakeholder;
- static versus dynamic timescale;
- representation versus interaction;
- prediction versus intervention;
- object identity versus relational meaning.

### Cross-concept analogy

Import a structural principle from another field. State the mapping and where it breaks. Avoid copying a named module solely for novelty.

### Contradiction elevation

Ask whether a surprising result exposes a broader mismatch between the task and its formulation. Do not stop at explaining the result.

### Untested premise

Find a claim the field relies on but does not directly measure. Prefer premises that affect many methods, not one implementation.

### Diagnostic absence

Find an important capability that current metrics cannot distinguish. A diagnostic story is strong only if the missing distinction changes method design or scientific conclusions.

## Quality screen

A promising story should satisfy most of these questions:

- Can the thesis be stated in one clear sentence?
- Is the problem consequential beyond the source paper?
- Does it expose a limitation shared by a family of methods?
- Can it generate two to four necessary and related subproblems?
- Would solving it change the design space rather than add a feature?
- Is there a minimal falsifiable claim?
- Can a first paper test the core thesis without solving the entire long-term vision?
- Does it target a value the field and user actually care about?
- Is the affected stakeholder and practical or scientific consequence explicit?
- Does its required evidence match the type of claim: benchmark, system cost, user study, robustness test, deployment evidence, or mechanistic analysis?

Do not mistake breadth for ambition. A vague universal goal is not a big story. The central causal or conceptual claim must remain precise.

## Compare stories within the domain

Evaluate candidates against the agreed value profile rather than a universal ranking. Make tradeoffs explicit. For example:

- An agent story may emphasize task capability, long-horizon reliability, human control, interaction burden, or inference cost.
- A recommender-system story may emphasize ranking quality, user experience, catalog scale, latency, cold-start behavior, or business constraints.

These are examples, not fixed taxonomies. Ask the user which objectives define a meaningful contribution in their subfield and current project. A story that only “刷指标” can still be valid when the gain attacks a recognized capability bottleneck; a story about experience needs evidence beyond offline metrics; an efficiency story must preserve the capability that matters.
