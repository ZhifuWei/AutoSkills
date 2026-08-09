# Preference model

## Layers

Keep four layers separate:

1. **Guardrails** — safety, authorization, privacy, and task boundaries. Preferences cannot override these.
2. **Preference profile** — durable user choices about content, structure, depth, style, interaction, evidence, automation, and environment.
3. **Task Skills** — executable instructions that may eventually encode approved preferences.
4. **Interaction evidence** — feedback supporting a preference. Retain only compact provenance, not transcripts.

This layered memory borrows the useful separation found in GenericAgent-style systems: interaction experience may inform durable behavior, but it does not directly become executable code.

## Preference fields

- `statement`: one general behavioral rule, phrased positively when possible.
- `scope`: `global`, `skill:<name>`, `task-family:<name>`, or `session`.
- `kind`: `content`, `structure`, `depth`, `style`, `interaction`, `automation`, `evidence`, or `environment`.
- `evidence`: `explicit` or `inferred`.
- `confidence`: `low`, `medium`, or `high`.
- `status`: `observed`, `confirmed`, `proposed`, `applied`, or `retired`.
- `first_seen`, `last_seen`, and `count`: compact provenance.

## Evidence rules

- Explicit reusable instruction: record as explicit, usually high confidence.
- Repeated consistent correction: record as inferred with appropriate confidence.
- One task-specific choice: keep session-local or narrowly scoped.
- Silence or lack of correction: never treat as evidence.
- Conflicting evidence: prefer the narrower scope and most recent explicit statement; surface unresolved conflicts before proposing code changes.

## Lifecycle

`observed` means evidence exists but durability is uncertain. `confirmed` means the user stated or affirmed it as reusable. `proposed` and `applied` refer to a particular adaptation workflow. `retired` preserves history without applying the preference.

Recording a preference never advances permission to modify code.
