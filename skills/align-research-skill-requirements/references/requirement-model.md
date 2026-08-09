# Requirement model

Store confirmed user defaults separately from per-Skill profiles. Keep current task deltas transient unless the runtime needs recovery.

## BMAD kernel

Each profile may contain `why`, `capabilities`, `constraints`, `non_goals`, and `success_signals`. Omit irrelevant fields rather than filling them with generic prose.

## Precedence

`current instruction > task delta > Skill profile > user defaults`. If equally scoped requirements conflict, surface the conflict and ask whether the newer statement replaces the older one.

## Lifecycle

Use `draft`, `confirmed`, or `retired`. Durable entries require explicit confirmation and compact provenance (`confirmed_at`, profile version). Never store inference as confirmation.

## Scope tests

- “This paper needs proof intuition” is task-level.
- “For theoretical papers, always include proof intuition” is a conditional read-paper requirement after confirmation.
- “Always answer me in Chinese” may be a user default after confirmation.

Environment facts are context, not preferences. A detected 24 GB GPU is a fact; “leave 4 GB free” is a requirement.
