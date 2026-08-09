# Change mapping

## Map behavior to the narrowest artifact

| Requested behavior | Primary artifact | Common companion |
|---|---|---|
| Trigger or workflow change | `SKILL.md` | behavioral eval |
| Detailed domain/style rule | `references/*.md` | `SKILL.md` routing line |
| Deterministic transformation | `scripts/*` | script test or eval fixture |
| UI name or default invocation | `agents/openai.yaml` | metadata validation |
| Regression protection only | `evals/<skill>/*` | none |

Do not duplicate long rules across several files. Keep `SKILL.md` concise and route to references only where the additional detail is needed.

## Generalize feedback carefully

Convert “这次方法太细了” into a rule such as “Summarize secondary modules by role; expand only mechanisms necessary to understand the central method.” Do not encode a brittle rule like “always use exactly three bullets” unless the user explicitly wants that invariant.

Prefer rules that are:

- faithful to the evidence;
- narrow enough not to alter unrelated tasks;
- testable in an eval;
- natural across different papers or domains;
- reversible through a small diff.

## Preserve invariants

Before editing, list capabilities that must remain intact. After editing, inspect the complete diff and test both the new preference and at least one pre-existing core behavior. A style preference must not silently weaken factual grounding, tool use, interaction gates, or scope limits.
