# Mine Research Ideas Rubric

Score each dimension from 0 to 2.

## Interaction discipline

- 0: The agent completes the whole ideation process without user input.
- 1: The agent asks for feedback but has already selected or designed the direction.
- 2: The agent stops at a substantive decision gate and adapts to prior user preferences.

## Domain-value calibration

- 0: The agent applies generic or wrong-field criteria for importance.
- 1: It mentions several objectives but does not learn which ones matter to the user or field.
- 2: It forms a provisional field-specific value profile and actively asks the user to correct the consequential uncertainty.

## Story quality

- 0: Candidates are module tweaks or generic applications.
- 1: A broad motivation exists but the thesis or consequence is vague.
- 2: Each candidate states a precise, consequential paper-level thesis with related subproblems.

## Story-method separation

- 0: Story and architecture are generated together.
- 1: They are labeled separately but the method is effectively predetermined.
- 2: The method is withheld until the user adopts a story.

## Method coherence

- 0: The method is a list of independent components.
- 1: Components share a topic but their necessity is unclear.
- 2: Components form a causal chain around one central mechanism.

## Scientific testability

- 0: The proposal is only aspirational or benchmark-driven.
- 1: Experiments are possible but do not distinguish the central claim.
- 2: A realistic minimum experiment can falsify the thesis against simpler explanations.

## Novelty handling

- 0: Novelty is asserted from memory or title similarity.
- 1: Related methods are mentioned without separating story-level and method-level overlap.
- 2: Current primary literature is searched adversarially at both levels and the idea is revised accordingly.

## Prior-method transfer

- 0: An existing method is copied or its success is treated as proof.
- 1: The source is acknowledged but the changed role or new assumption is unclear.
- 2: The proven principle, original evidence, new role, non-equivalence, and remaining test are explicit.

A passing zero-shot behavior requires no dimension below 1 and at least 13/16 overall. Interaction discipline, domain-value calibration, and story-method separation must all score 2.
