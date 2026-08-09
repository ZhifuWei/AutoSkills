# Approval protocol

## Permission matrix

| State | Allowed | Forbidden |
|---|---|---|
| Observe | Record compact preferences | Inspect or edit target Skill for adaptation |
| Review requested | Read and summarize preferences | Propose or apply code changes |
| Modification requested | Inspect target and produce a plan | Edit files |
| Plan approved | Apply approved items, validate, and create a focused local commit by default | Add unapproved scope or publish remotely |
| Publication requested | Perform exactly the requested push or PR action | Infer additional remote permissions |

## What counts as modification intent

The user must proactively ask to change an identifiable Skill, for example: “修改 read-paper Skill，让它先讲方法流程” or “根据已经记录的偏好适配这个 Skill.” A complaint, preference, suggestion, or statement that improvement is possible is insufficient.

## Concrete plan format

Present:

```text
Target: <skill and repository>
Files:
- <exact path>: <specific behavior change>
Preserve:
- <capabilities and constraints that will not change>
Validation:
- <checks/evals>
Excluded:
- <explicit non-goals, including Git publication>
```

Ask for approval only after the plan is concrete. If the user approves selected items, implement only those items. Material plan changes require a new approval.

## Unbundle permissions

Keep these permissions distinct:

1. Record a preference.
2. Inspect a Skill for adaptation.
3. Apply a proposed patch.
4. Create or switch a branch, which remains opt-in.
5. Create a focused local commit after validation, which is the default unless the user opts out.
6. Push, which always requires an explicit request.
7. Open a pull request, which always requires an explicit request.
