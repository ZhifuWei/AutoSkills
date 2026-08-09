# Git workflow

## Read-only baseline

After explicit modification intent, inspect repository root, status, current branch, relevant diffs, and tracked/untracked target files. Treat every pre-existing change as user-owned. Do not clean, reset, stash, or overwrite it.

## Working-tree change

After plan approval, make the smallest patch possible. Re-read edited files, run validation, and inspect `git diff --check`, target diffs, and status. Separate this Skill's changes from unrelated modifications in the report.

## Local commit and remote authorization

After an approved patch passes validation, create a focused local commit by default unless the user explicitly asks to leave it uncommitted. Stage only files or hunks belonging to the approved plan; never absorb unrelated working-tree changes. Do not create or switch branches merely to commit.

Push and pull request creation remain independent remote mutations and always require an explicit user request. Before pushing, confirm the remote and branch. Never force-push unless the user explicitly requests it and the exact risk is clear.

Do not use destructive commands such as `git reset --hard`, `git checkout --`, or broad cleanup operations as part of personalization.
