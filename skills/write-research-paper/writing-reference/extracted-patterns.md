# Initial exemplar-derived writing patterns

## Evidence boundary

These are source-tagged module and paper-type candidates from the five locally available PDFs. They are not yet personal preferences or venue-wide rules. The final TPAMI and TKDE PDFs are still required before extracting journal-specific layout and extension patterns.

## Survey module candidates

Source: *Data Augmentation for Sequential Recommendation: A Survey*, arXiv preprint.

- Define the field's organizing problem before presenting the taxonomy.
- Explain why, what, and how the surveyed technique is used before enumerating method families.
- Organize methods by a conceptual axis that lets readers compare assumptions and operations, then supplement the taxonomy with advantages, disadvantages, representative results, and future directions.
- State how the survey differs from nearby surveys so its coverage boundary is visible.
- Use this source for survey reasoning and taxonomy construction, not yet as evidence of final TKDE layout or journal-level prose.

## Introduction module candidates

Across the conference exemplars, the Introduction usually moves from task context to the closest solution family, identifies a precise unresolved limitation and its consequence, then introduces the framework and previews the contributions. The useful variation lies in how that sequence is realized, not in turning each paper into a reusable story template.

- *Uniform Sequence Better*: establish the task, identify the missing temporal signal in order-only modeling, use an early example or diagnostic to make the issue concrete, report the motivating observation, and then introduce the method and contributions.
- *Augmenting Sequential Recommendation with Balanced Relevance and Diversity*: move from sparsity and augmentation families to the meanings of relevance and diversity, visualize the two undesirable extremes, explain why a naive combination is insufficient, and then present the framework and contributions.
- *Data Augmentation as Free Lunch*: introduce conventional training-time augmentation, explain its deployment and retraining cost, motivate the test-time alternative, state the empirical questions and findings, and derive the proposed solution from those findings.
- *Tail-Aware Data Augmentation*: establish sequential and long-tail recommendation, group existing solutions by approach, name two concrete limitations, and map the framework overview to those limitations before summarizing evidence and contributions.

Prefer smooth old-to-new transitions, explain a field-specific concept when it first becomes necessary, and give a diagnostic figure or observation enough interpretation before moving to the method.

## Related Work module candidates

- Organize prior work by mechanism or problem family rather than as a chronological list of paper summaries.
- Give each family a compact internal progression: shared idea, representative approaches, what they enable, what remains unresolved, and how that boundary connects to the current work.
- Use a taxonomy only when it helps distinguish the paper's position. Avoid repeating the full motivation already established in the Introduction.
- Keep neighboring areas distinct—for example sequential recommendation, data augmentation, and long-tail recommendation—then make their relationship explicit at the subsection boundary.

## Method module candidates

- Begin with a framework overview that fixes the data flow and the role of the major components. Introduce notation or preliminaries only when later equations depend on them.
- Present components in execution order. For each component, state its local purpose, inputs and outputs, mechanism, necessary equations, and connection to the next component.
- Define the intended behavior of an operator before presenting its formula; use equations to make the mechanism precise rather than to substitute for explanation.
- Keep empirical findings and proposed mechanisms distinct when an analysis motivates the design, as in *Data Augmentation as Free Lunch*.
- Preserve the natural hierarchy among components instead of allocating equal space to every auxiliary detail.

## Experiments module candidates

- Use a claim-driven order: setup, main comparison, ablation, diagnostic or hyperparameter analysis, and efficiency/generalization when those properties are claimed.
- Explain datasets, baselines, and metrics only to the depth needed to interpret the results; avoid turning setup into a catalogue.
- Write result paragraphs as observation → meaningful comparison → plausible explanation → connection to the supported claim. Do not narrate table cells one by one.
- Align ablations with named mechanisms and align diagnostic analyses with the explanation established earlier in the paper.
- For target-group work, pair overall results with head/tail or other group-specific evidence. For deployment-oriented work, include runtime or retraining cost in the main evidence chain.
- Select analyses to match the paper: relevance/diversity diagnostics for balanced augmentation, operator and sequence analyses for time-aware augmentation, or generalization and efficiency for test-time augmentation.

## Abstract module candidates

- Compress the paper into problem context, precise limitation, proposed framework, one or two defining mechanisms, and the strongest bounded evidence.
- Keep detailed settings, implementation steps, and secondary analyses out of the Abstract.
- Match claim strength to the reported experiments and keep terminology synchronized with the Introduction and Method.

## English expression candidates

### Corpus stance

Treat this user-selected corpus as a strong positive reference for English writing. Its main value lies in recurring lexical logic, direct technical verbs, explicit causal progression, and compact conference-style information flow. Learn these tendencies proactively instead of scanning the papers mainly for errors.

### Prefer

- Direct verbs with concrete objects: `mitigate data sparsity`, `retain sequential patterns`, `preserve preference information`, `capture co-occurrence`, and `fuse representations`.
- Contrastive sentences that name both sides of a tradeoff using `while`, `whereas`, or `however`, followed by the scientific consequence.
- Causal progression in which a limitation is immediately connected to what it prevents the model from learning or doing.
- Evidence verbs calibrated to support: `we observe` for measurements, `results indicate` for bounded interpretation, and `experiments demonstrate` only when the comparison directly supports the claim.
- Old-to-new flow: begin from the known task or limitation, then end the sentence on the new concept that the next sentence develops.

### Reuse boundary

- Learn recurring expressions and collocational logic as positive candidates, but keep the original section and source attached until the pattern is corroborated.
- Preserve author-specific wording in the audit notes without automatically turning every isolated phrase into a universal rule.
- Raise a language warning only when reliable usage evidence is strong enough; do not use the learning pass as a general proofreading pass.
- Generate fresh sentences for the current paper rather than copying distinctive source wording.

The target is natural academic English that preserves the confirmed meaning while following the corpus's strongest recurring expression patterns.
