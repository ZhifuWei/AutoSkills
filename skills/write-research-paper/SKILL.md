---
name: write-research-paper
description: Collaboratively plan, draft, revise, or restructure submission-oriented AI, machine-learning, data-mining, information-retrieval, and recommender-systems research papers. Use when the user wants to turn confirmed ideas, methods, code, experiments, notes, or an existing manuscript into Chinese Markdown drafts and/or an English LaTeX paper for venues such as SIGIR, KDD, WWW, NeurIPS, ICML, or ICLR. Support from-scratch writing, continuation of partial manuscripts, and revision of existing papers; refine an unclear paper story, calibrate current venue rules and taste from strong exemplars, apply personal and section-module memories separately, and preserve claim-evidence integrity. Do not fabricate results or citations, run experiments by default, or replace formal peer review.
---

# Write Research Paper

Turn finished or partially finished research into a reviewer-readable manuscript through explicit story, venue, architecture, and section-writing gates. Keep the researcher in control of scientific claims and substantive interpretations.

## Load the user's requirements

Before beginning a new manuscript or material rewrite, load the confirmed `write-research-paper` requirement profile. If it is missing, or the current task introduces an uncovered venue, language, approval, file-edit, citation, or output choice, invoke `align-research-skill-requirements` with the available project context. Resume here only after receiving the confirmed effective-requirements contract.

Keep personal preferences in the canonical `.autoskills/requirements.json`. Do not save personal preferences in module or venue memory. Treat the current venue, paper, deadline, track, and one-off section request as task-level unless the user explicitly generalizes them.

## Identify the writing scenario

Classify the task without forcing a full pipeline:

1. `from-scratch` — research materials exist but no manuscript does;
2. `continue` — an outline, Chinese draft, Markdown, or partial LaTeX manuscript exists;
3. `revise` — an existing paper needs story, structure, section, language, length, or feedback-driven revision.

For a narrow section edit, load only the relevant state and module reference. For a whole-paper task, follow all applicable gates below.

## Audit the source material

Inspect the strongest available inputs:

- confirmed Idea or proposal;
- method description, equations, implementation, and code;
- experiment logs, result files, tables, and figures;
- reading or survey outputs and verified literature;
- user-approved discussion conclusions;
- Chinese drafts and existing LaTeX files;
- bibliography and target venue template.

Build an internal evidence ledger separating:

- verified project fact;
- verified literature fact;
- user-endorsed interpretation;
- plausible but unverified explanation;
- missing information;
- superseded or rejected material.

Never invent a result, number, baseline, citation, method detail, or user position. Mark a missing element with a clear placeholder or ask a blocking question. Do not run experiments, alter scientific code, or obtain new results unless the user explicitly starts that task.

## Refine the paper story

Read [references/story-development.md](references/story-development.md) when the central narrative is not already confirmed or when the existing Introduction and method do not form one coherent claim.

For method-first projects, inventory the implemented mechanisms and stable findings, then infer the larger common problem they may address. Generate two to four candidate stories with:

1. central problem;
2. one-sentence thesis;
3. why the method follows;
4. strongest available evidence;
5. unsupported leap or reviewer risk.

Ask the user to choose, combine, reject, or redirect the candidates. Do not write the full paper until the user confirms a `Narrative Contract` containing the central tension, thesis, principal mechanism, necessary supporting mechanisms, evidence, claim boundaries, and intended reviewer takeaway.

Do not elevate every component to an equal contribution. Schedulers, regularizers, grouping, preprocessing, and engineering aids remain supporting mechanisms unless they independently change the scientific claim.

## Calibrate the target venue

Read [references/memory-and-venue.md](references/memory-and-venue.md) before learning or applying a venue style.

For every new venue/year/track combination:

1. verify current official template, page-count policy, anonymity, mandatory statements, supplementary-material rules, and other desk-reject-sensitive requirements from official sources;
2. ask for user-selected exemplars or select a compact set of recent Best/Outstanding, Oral/Spotlight, highly cited, same-type, and user-authored accepted papers;
3. separate official rules, recurring venue taste, paper-type patterns, and single-example observations;
4. show a short `Venue Contract` with sources, dates, and confidence before applying consequential style choices.

Use [references/venue-sigir.md](references/venue-sigir.md) as the initial SIGIR seed. Recheck official rules for the actual submission year; a prior accepted paper or old template is not authoritative.

## Merge three memories at task time

Keep durable memory stores distinct:

1. `Personal memory` — confirmed user preferences in `.autoskills/requirements.json`;
2. `Module memory` — reusable section craft in this Skill's module references;
3. `Venue memory` — official rules and venue taste, including dated workspace caches when created.

Resolve the current writing contract in this order:

```text
official current venue requirements
> explicit current-task instruction
> paper evidence and Narrative Contract
> confirmed personal memory
> venue-supported taste
> paper-type module patterns
> cross-venue module defaults
> single-example suggestions
```

Official constraints control validity, not personal voice. When personal preference and venue taste conflict without a hard rule, explain the tradeoff and ask the user. Never silently rewrite either durable memory during task-time merging.

## Design the manuscript architecture

Read [references/paper-architecture.md](references/paper-architecture.md) for a whole paper or structural rewrite. Produce:

- paper and contribution type;
- section structure and page budget;
- claim assignment by section;
- figure, table, and equation plan;
- Claim-Evidence Map;
- main-text versus appendix allocation;
- section writing order.

Show the architecture to the user and wait for confirmation before drafting a whole paper. Prefer a disposable early Introduction for framing, then rewrite the final Introduction after Method and Experiments accurately establish what the evidence supports.

## Draft by module

Before drafting or materially revising a section, load only its relevant reference:

- Introduction or story-facing rewrite → [references/module-introduction.md](references/module-introduction.md)
- Method or problem formulation → [references/module-method.md](references/module-method.md)
- Experiments validating a method → [references/module-experiments.md](references/module-experiments.md)
- Empirical or diagnostic study as a contribution → [references/module-empirical-study.md](references/module-empirical-study.md)
- Abstract, Related Work, conclusion, figures, tables, or cross-section prose → [references/section-writing.md](references/section-writing.md)

Create a compact section contract before prose: section purpose, required claims, evidence anchors, paragraph roles, length budget, and transition to adjacent sections. Draft full paragraphs, then reverse-outline them. Revise structure when the extracted paragraph roles do not reproduce the intended argument.

## Support Chinese and English stages

Default to Chinese Markdown for reasoning-intensive drafting when this matches the confirmed profile. Keep Chinese drafts separate from the venue LaTeX project, for example under `draft_zh/`. Use them to let the user modify story, logic, and technical explanation.

Translate confirmed Chinese content into English by preserving technical meaning while rewriting for the active module and venue contract. Do not translate sentence by sentence mechanically. Keep equations, symbols, citation keys, figure/table references, numbers, terminology, and claim strength synchronized. Mark the English section stale when later Chinese edits materially change its meaning.

## Edit existing manuscripts safely

- Preserve user-authored meaning and project conventions.
- Inspect the root LaTeX file, macros, bibliography, section files, and figure paths before editing.
- State the planned section-level changes before a major rewrite.
- Do not replace an entire manuscript merely to restore the default structure.
- Keep accepted user edits unless they conflict with evidence or explicit new instructions.
- Do not change the official template, margins, font sizes, spacing, or anonymity settings to gain space.
- Do not compile or install LaTeX dependencies unless requested or already part of the confirmed workflow.

Use the sanitized SIGIR skeleton in `assets/venues/sigir-method-paper/` only when the user wants a new SIGIR method-paper project and the current official template remains compatible. Never overwrite an existing project with it.

## Validate before handoff

For each completed section, check:

- paragraph roles and transitions;
- claim-evidence alignment;
- terminology and notation consistency;
- citation existence and support;
- personal preference compliance;
- module quality;
- venue-specific overlay and hard rules.

For a whole manuscript, additionally verify:

- title, abstract, Introduction, hero figure, Method, Experiments, and conclusion express the same central story;
- every Introduction contribution appears in the Method or evidence;
- every principal mechanism receives an appropriate test;
- every headline number is traceable to a result artifact;
- causal language is supported or weakened;
- auxiliary findings do not displace the central evidence;
- no template or anonymity rule has been violated.

Return changed files or draft sections, a concise change summary, unresolved scientific decisions, missing evidence, and any unverified venue requirement. Leave formal acceptance prediction and adversarial peer review to a separate Reviewer Skill.
