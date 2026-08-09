# Adding an AutoSkills adapter

For every new task Skill:

1. Add a direct reference file in this directory listing consequential choices, defaults, mandatory questions, and task-only fields.
2. Add the adapter to the routing table in `SKILL.md`.
3. Add first-use, delta, conflict, and time-budget eval cases.
4. Add a short requirement hook near the start of the target Skill.

The target hook loads a confirmed contract, invokes this Skill only when a profile is missing or the task introduces a material gap, then resumes domain execution. The adapter contains domain choices; this Skill owns interaction, confirmation, storage, and conflict resolution.
