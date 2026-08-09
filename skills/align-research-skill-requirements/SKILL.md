---
name: align-research-skill-requirements
description: Establish, validate, retrieve, and incrementally update user requirements for the AutoSkills research workflows: survey-research-direction, read-paper, write-paper-notes, mine-research-ideas, write-research-paper, and future project Skills with an added adapter. Use on a supported Skill's first invocation, when its confirmed profile is missing, when the current task introduces a material gap or conflict, or when the user asks to review or change that Skill's requirements. Use a time-conscious interactive process, maintain user-, Skill-, and task-level requirements separately, and return a confirmed contract to the target Skill. Never modify the target Skill or silently promote inferred or temporary requirements.
---

# Align Research Skill Requirements

Serve as AutoSkills' requirement router. Learn enough to improve the active research workflow while treating the user's time as a first-class cost.

## Route to the supported Skill

Identify the target Skill and read only its adapter:

- `survey-research-direction` → [references/survey-research-direction.md](references/survey-research-direction.md)
- `read-paper` → [references/read-paper.md](references/read-paper.md)
- `write-paper-notes` → [references/write-paper-notes.md](references/write-paper-notes.md)
- `mine-research-ideas` → [references/mine-research-ideas.md](references/mine-research-ideas.md)
- `write-research-paper` → [references/write-research-paper.md](references/write-research-paper.md)

If a future AutoSkills Skill has no adapter, perform a lightweight alignment from its `SKILL.md`, explicitly mark the coverage provisional, and recommend adding an adapter and eval later. Do not present this Skill as a universal requirement framework.

## Load the existing profile

Use `.autoskills/requirements.json` in the active workspace when local persistence is appropriate. Keep `.autoskills/` ignored by Git. Use `scripts/requirements_store.py` to inspect and atomically update confirmed profiles. Pass a newly confirmed profile through `put --stdin`; do not create a second profile JSON beside the canonical store.

Resolve requirements in this order:

```text
current explicit instruction
> current task delta
> confirmed target-Skill profile
> confirmed user defaults
```

Read [references/requirement-model.md](references/requirement-model.md) for the schema, scope, and conflict rules.

## Choose alignment depth

Use a BMAD-inspired depth appropriate to the cost of misunderstanding:

- **Quick** — the request and existing profile are sufficient; ask zero or one question.
- **Standard** — first use of a normal research Skill; finish in roughly one or two short rounds.
- **Deep** — costly, risky, long-running, or highly autonomous work; cover resources, permissions, success, and stopping conditions.

Do not ask for information available from the task, repository, paper, or environment.

## Build the requirement kernel

Capture only the relevant parts of:

```text
Why            the actual purpose
Capabilities   what the Skill should do
Constraints    limits, tradeoffs, permissions, and resources
Non-goals      what it should not do
Success signal how the user will judge a good result
```

This kernel follows BMAD, but its content comes from the target adapter and current task.

## Ask with a question budget

Use a compressed Superpowers-style interaction:

1. Inspect context before asking.
2. Rank unknowns by their effect on quality, cost, risk, or workflow.
3. Ask only high-impact unknowns; group two or three tightly related questions when efficient.
4. Briefly explain unfamiliar alternatives and recommend a default.
5. Use reversible defaults for low-impact choices and disclose them in the draft.

Typical budgets: Quick `0–1`, Standard `2–5` total across short rounds, Deep only as many as needed to remove consequential ambiguity. A budget is a target, not permission to omit a blocker.

Read [references/interaction-policy.md](references/interaction-policy.md) before first-use or Deep alignment.

## Clarify and validate

Use Spec Kit-inspired checks internally before showing the draft:

- completeness of load-bearing requirements;
- clarity and absence of ambiguous qualifiers;
- consistency across scopes;
- observable success signals;
- fit with the target Skill's responsibility.

Ask the user only about unresolved issues that matter. Do not display a ceremonial checklist unless requested.

## Confirm and persist

Present durable target-Skill requirements separately from the current task delta. Ask the user to confirm or correct them. Persist only explicitly confirmed durable requirements; task deltas expire with the task unless the user explicitly promotes them.

Silence, satisfaction, repeated behavior, and conversation history may guide a question but are not confirmation.

Return this contract to the target Skill:

```yaml
target_skill: <name>
alignment_mode: quick | standard | deep
profile_version: <number or none>
effective_requirements: <resolved requirements>
task_delta: <current-task-only changes>
assumptions: <reversible defaults>
unresolved: <blocking questions only>
```

## Maintain incremental changes

Use an OpenSpec-inspired baseline-plus-delta model. On later calls, load the baseline and ask only about material changes. At task completion, offer promotion only when a task delta appears reusable; never interrupt merely to promote it.

## Keep strict boundaries

- Store compact requirements, not transcripts, credentials, private source material, or hidden personality models.
- Do not modify any target Skill, prompt, reference, script, or eval.
- Do not execute the target research task; return control with the contract.
- Do not broaden a Skill-specific requirement across Skills without explicit confirmation.
- Do not repeat full onboarding when a valid profile exists.
- Do not leave intermediate profile files in `.autoskills/`; `requirements.json` is the only persistent requirement database.

Read [references/integration-contract.md](references/integration-contract.md) when adding a new AutoSkills Skill.
