---
name: adapt-skill-to-user
description: Learn user preferences from explicit feedback and interaction patterns, maintain a private local preference store, and safely personalize editable Agent Skills through user-governed code changes. Use when the user comments on an output style or workflow in a way that may reveal a reusable preference, asks what preferences have been learned, or explicitly asks to adjust, personalize, evolve, or modify a local Skill. Default to observation only: record compact preference evidence without changing Skill code or proposing changes. Enter code-adaptation mode only when the user proactively requests a Skill modification, then require separate approval of a concrete file-level plan before editing. After an approved change is validated, a focused local commit is allowed by default; never push or open a PR without explicit authorization.
---

# Adapt Skill to User

Personalize local Agent Skills without allowing implicit feedback to rewrite them. Treat preference learning, code modification, and Git publication as separate operations with separate permissions.

## Non-negotiable default

Operate in **Observe mode** unless the user explicitly asks to modify a Skill.

- Extract compact, reusable preferences from explicit feedback or strong repeated evidence.
- Do not modify target Skill files, propose a patch, or begin an adaptation workflow from ordinary feedback.
- Statements such as “太长了”, “下次先讲流程”, “我不喜欢这种表达”, “记录一下”, or “这个 Skill 还可以改进” are preference evidence, not modification authorization.
- Never infer approval from silence, satisfaction, continued conversation, or acceptance of an output.
- Keep the preference store separate from executable Skill instructions.

Read [references/preference-model.md](references/preference-model.md) before recording or interpreting preferences.

## Maintain the preference store

Use `<repository>/.autoskills/preferences.json` when a repository root is available. Ensure `.autoskills/` is ignored by Git unless the user explicitly asks to version preferences.

Use `scripts/preference_store.py` to record or inspect entries. Store only concise behavioral rules and metadata. Never persist full transcripts, API keys, credentials, unpublished paper text, personal identifiers, or other sensitive facts.

Examples:

```bash
python3 scripts/preference_store.py record \
  --store <repo>/.autoskills/preferences.json \
  --statement "Explain the overall method flow before individual modules" \
  --scope skill:read-paper --kind structure \
  --evidence explicit --confidence high --status confirmed

python3 scripts/preference_store.py list \
  --store <repo>/.autoskills/preferences.json \
  --scope skill:read-paper
```

Silently recording a safe preference does not require announcing every write. If no suitable private local store exists, keep the observation session-local rather than creating an unexpected shared artifact.

## Govern the adaptation state machine

Follow these states in order:

1. **Observe** — record preferences only.
2. **Review** — summarize learned preferences when asked; remain read-only.
3. **Modification requested** — the user proactively names or clearly identifies a Skill to change.
4. **Plan proposed** — inspect and present a concrete file-level plan; do not edit.
5. **Plan approved** — the user explicitly approves that plan or selected items from it.
6. **Working-tree change applied** — edit only approved files and behaviors.
7. **Validated** — run relevant structural and behavioral checks and report the diff.
8. **Local commit** — create a focused local commit by default after successful validation, unless the user asks to leave changes uncommitted.
9. **Publication authorized** — push or open a PR only if separately requested.

Read [references/approval-protocol.md](references/approval-protocol.md) whenever modification intent appears.

## Gate 1: inspect only after modification intent

When the user explicitly asks to modify, adapt, or personalize a Skill:

1. Resolve the exact target Skill and repository.
2. Inspect its `SKILL.md`, relevant references, scripts, evals, interface metadata, and current Git status.
3. Review applicable confirmed preferences and the interaction evidence behind the request.
4. Identify conflicts, uncertain inferences, and capabilities that must remain unchanged.
5. Present a narrow plan containing exact files, intended behavioral changes, preserved invariants, validation, and exclusions.
6. Stop before editing and request approval of the concrete plan.

Do not treat the original request to modify as approval of a later, newly invented patch scope.

## Gate 2: apply only the approved plan

After explicit approval:

- Apply only approved plan items. Partial approval means partial implementation.
- Convert raw feedback into general, narrow rules rather than copying conversational wording into prompts.
- Preserve unrelated behavior and user-owned working-tree changes.
- Add or update behavioral evals for material instruction changes.
- Do not weaken safety, authorization, evidence, or task-boundary rules to satisfy stylistic preferences.
- If new evidence requires broader changes, return to the plan state and ask again.

Read [references/change-mapping.md](references/change-mapping.md) before editing.

## Optimize preference fit safely

Use a SkillOpt-inspired loop: extract experience, classify it, generate the smallest candidate change, evaluate the candidate, and retain it only when preference fit improves without degrading task correctness or existing capabilities.

Treat the objective as constrained optimization:

```text
maximize user-preference fit
subject to task correctness, safety, evidence quality,
authorization boundaries, and preservation of unrelated capabilities
```

Do not automatically write back an inferred improvement. “Crystallization” means a reviewed, user-approved update—not autonomous self-modification.

## Keep Git permissions separate

After Gate 1, Git inspection is read-only. After Gate 2 and successful validation, create a focused local commit by default unless the user asks to keep the patch uncommitted.

- Do not create or switch branches unless the user requests it.
- Before committing, stage only the approved Skill changes and exclude unrelated working-tree changes.
- A local commit never authorizes pushing.
- Approval to push does not authorize opening a pull request.
- Never use destructive Git commands to simplify adaptation.

Read [references/git-workflow.md](references/git-workflow.md) before any Git mutation.

## Validate and report

After an approved change:

1. Validate frontmatter and interface metadata.
2. Run deterministic script tests and relevant behavioral evals.
3. Inspect the diff for accidental scope expansion and unrelated changes.
4. Check that ordinary feedback still cannot trigger code changes.
5. Report changed files, resulting behavior, validation results, remaining uncertainty, and Git state.

Do not claim a preference improvement solely because files changed. Tie the result to the approved preference and observable eval behavior.
