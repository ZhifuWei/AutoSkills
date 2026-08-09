# Personal Writing Memory Design

This document defines the user's durable paper-writing preferences. Keep it separate from venue knowledge.

## Storage

Store confirmed personal preferences in the `write-research-paper` profile inside the workspace's canonical `.autoskills/requirements.json`. Do not create a second personal-profile file, copy chat transcripts, or write personal preferences into a venue memory.

The repository contains only the schema and workflow. A deployed user's actual profile remains local and Git-ignored.

## What belongs here

- preferred drafting language and translation workflow;
- interaction checkpoints and approval granularity;
- preferred story-development process;
- section structure and explanation depth when not dictated by a venue;
- prose tendencies, terminology choices, and disliked expressions;
- figure and table preferences;
- LaTeX project organization and edit boundaries;
- persistent preferences for claims, evidence, citations, and revision.

Do not store:

- a conference's official rules or inferred taste;
- one paper's temporary page budget or task-specific constraint;
- full drafts, source papers, private datasets, or conversations;
- a preference inferred from one edit without confirmation.

## Update policy

1. Observe candidate preferences from user instructions and revisions.
2. Apply explicit task instructions immediately as task-level requirements.
3. Ask before promoting an inferred or repeated pattern to durable personal memory.
4. Store only the confirmed compact rule, its scope, and confirmation date.
5. Preserve explicit negative preferences such as expressions or structures the user rejects.
6. When a new instruction conflicts with memory, ask whether it is task-specific or a lasting update.
7. Never modify Skill code or push Git history as a side effect of updating personal memory.

## Suggested profile shape

```yaml
skill: write-research-paper
status: confirmed
profile_version: 1
requirements:
  workflow:
    draft_language: zh-markdown
    final_language: en-latex
    approval_mode: section-by-section
  story:
    preferences: []
    rejected_patterns: []
  prose:
    preferences: []
    rejected_patterns: []
    terminology: {}
  sections: {}
  figures_and_tables: {}
  latex: {}
confirmed_at: YYYY-MM-DD
```

Keep the profile compact. Store decisions, not the evidence or conversation that produced them.

## Merge at task time

Resolve a writing task in this order:

1. official current-year venue constraints;
2. explicit current-task instructions;
3. confirmed personal writing memory;
4. venue-supported style memory;
5. paper-type-supported patterns;
6. single-example observations as optional suggestions only.

Official constraints control validity, but not voice. If personal preference and venue taste differ without a formal rule, explain the tradeoff and ask the user which one to prioritize.

Produce one task-level writing contract after merging. Do not merge the two durable stores themselves.
