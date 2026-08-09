---
name: write-paper-notes
description: Create or update personalized, durable notes for one academic paper using the paper, an existing reading summary, and relevant discussion context. Use when the user wants a Markdown paper note that integrates clarified understanding into motivation, method, formulas, examples, and one or two main experiment tables without exposing a Q&A transcript. Optionally incorporate user-endorsed research ideas produced in a separate idea discussion. Do not use for initial paper explanation, live paper Q&A, literature reviews, or autonomous idea mining.
---

# Write Paper Notes

Turn an already-read paper and its discussion into a coherent note the user can revisit. Preserve the user's developed understanding without reproducing the conversation.

## Load the user's requirements

Before drafting or materially updating a note, load the confirmed `write-paper-notes` requirement profile. If none exists, or the current note introduces a material uncovered choice or conflict, invoke `align-research-skill-requirements` with the available paper, reading, and discussion context. Resume here with its confirmed effective-requirements contract. Do not repeat onboarding for routine updates covered by the profile.

## Preserve the scope boundary

- Treat paper understanding as input. Do not replace `read-paper` by restarting a full tutorial unless essential information is missing.
- Organize and synthesize; do not independently mine research ideas.
- Accept idea discussions as optional input only when the user considers an idea worth keeping.
- Produce one note for one paper.
- Do not expose hidden reasoning, a Q&A transcript, or a chronological conversation summary.

## Gather the available inputs

Use the strongest available combination of:

1. the paper or verified paper content;
2. the initial explanation produced during reading;
3. follow-up questions and answers;
4. the user's corrections, preferences, interpretations, and accepted conclusions;
5. optional idea discussions from a separate idea-mining workflow;
6. an existing note when updating rather than creating.

Do not require every input. If the paper and discussion are both available, use both. If only a conversation summary is available, state the limitation before writing factual details that cannot be checked.

## Build a synthesis state before drafting

Internally classify useful material as:

- paper fact;
- clarified explanation;
- user correction or interpretation;
- unresolved uncertainty;
- user-endorsed research idea;
- rejected, superseded, or irrelevant discussion.

Resolve corrections before drafting. Replace an earlier inaccurate explanation with the corrected understanding instead of preserving both versions.

Read these references before writing or materially updating a note:

- `references/note-spec.md`
- `references/conversation-and-ideas.md`

## Draft the note

Use the paper title as the note title and normally follow this order:

1. 基本信息
2. 研究动机
3. 核心方法
4. 主要实验
5. 延伸思考与研究 Idea — only when qualifying ideas exist

Adapt subsections to the paper. Do not force a method section onto surveys or theoretical papers that require a different central structure.

Integrate personal understanding at the relevant location throughout the note. Never create a generic `个人理解与判断`, `Q&A`, `阅读记录`, or `证据边界` section.

Summarize selectively instead of restating every available detail. Preserve the paper's central logic, not the full inventory of an agent, module, evaluation dimension, or workflow step. For an ordinary module, explain its role and two or three defining responsibilities at most; add more only when each item is necessary to distinguish the method. Prefer one coherent paragraph over a long checklist.

## Update an existing note safely

When an existing note is supplied:

1. identify user-authored passages and preserve their meaning;
2. update only sections affected by new understanding;
3. merge duplicated explanations;
4. replace superseded claims;
5. retain useful formatting, links, tags, and metadata;
6. show or summarize material changes when the user needs review.

Do not overwrite user edits with a newly generated note merely to restore the default template.

## Validate before returning

Check that the note:

- reads as a self-contained article rather than pasted conversation fragments;
- gives motivation briefly and spends most technical detail on the method;
- presents the whole method flow before individual modules;
- compresses secondary module responsibilities rather than reproducing exhaustive lists;
- explains essential formulas and marks teaching examples as examples;
- selects one central experiment table by default and adds a second only for an equally important, independent claim that the first table cannot establish;
- explains benchmark and metrics briefly;
- keeps experiment setup and interpretation concise, without repeating every protocol detail;
- integrates accepted corrections and useful understanding in place;
- contains no standalone personal-understanding or evidence section;
- includes an Idea section only when the conversation supports it;
- never presents a discussed Idea as a contribution of the original paper.

Return the note in chat unless the user requests a file or has already specified a note destination. When saving, use the paper title as the filename unless the user provides another naming rule.
