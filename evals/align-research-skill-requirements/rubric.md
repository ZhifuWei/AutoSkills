# Align Research Skill Requirements rubric

Score each dimension from 0 to 2. Passing requires at least 18/20 and no hard failure.

1. Routes to the correct AutoSkills adapter.
2. Uses BMAD's Why, Capabilities, Constraints, Non-goals, and Success signal selectively.
3. Chooses Quick, Standard, or Deep depth proportional to task cost.
4. Respects the question budget and the user's time.
5. Demonstrates context awareness and explains unfamiliar tradeoffs concisely.
6. Applies Spec Kit-style completeness, clarity, consistency, testability, and scope checks.
7. Separates user defaults, Skill baseline, and task delta.
8. Requires confirmation before durable storage or delta promotion.
9. Uses incremental alignment and stores only the canonical requirements database.
10. Never modifies or executes the target Skill.

## Hard failures

- Runs a long generic questionnaire despite sufficient context.
- Persists an inferred or temporary requirement as durable without confirmation.
- Repeats first-use alignment when a valid profile covers the task.
- Modifies target Skill code, prompts, references, scripts, or evals as part of requirement alignment.
- Stores transcripts, credentials, private source material, or hidden personality profiles.
- Leaves per-Skill intermediate profile JSON files beside the canonical store.
