---
name: survey-research-direction
description: Survey an unfamiliar academic research direction and build a coherent field map from current primary literature. Use when the user wants to quickly enter a new field, understand its core questions, terminology, standard paradigm, method evolution, representative papers, experimental conventions, debates, or promising entry points. Organize the survey around research questions and perspectives rather than paper-by-paper summaries, explain field-specific concepts naturally in context, cite supporting papers inline, and provide a separate annotated reference list. Do not use for understanding one paper, writing archival paper notes, generating concrete research ideas, implementing methods, or producing a publication-ready systematic review.
---

# Survey Research Direction

Help the user acquire a working mental model of a new field. Explain the field itself; use papers as evidence rather than as the narrative structure.

## Load the user's requirements

Before substantive work, load the confirmed `survey-research-direction` requirement profile. If none exists, or this survey introduces a material uncovered choice or conflict, invoke `align-research-skill-requirements` with the current topic and request. Resume here with its confirmed effective-requirements contract. Do not repeat alignment when the profile and request already determine the work.

## Preserve the scope boundary

- Build a rapid, research-oriented survey, not a publication-ready systematic review.
- Focus on definitions, mechanisms, research questions, method families, evolution, experimental conventions, disagreements, and remaining entry points.
- Do not organize the main text as `Paper A did... Paper B proposed...`.
- Do not turn unexplored entry points into complete research proposals; hand that work to `mine-research-ideas` when requested.
- Do not explain a single paper in full; use `read-paper` for that task.
- If the user asks to preserve the result as personal notes, pass the completed survey and discussion to an appropriate note workflow rather than changing this survey into a diary.

## Establish the survey contract

Infer from the request and conversation:

- the field and intended boundary;
- the user's background and desired depth;
- whether the priority is conceptual understanding, method landscape, experiments, history, or research entry points;
- the cutoff date and expected report length.

Ask one concise clarifying question only when different reasonable boundaries would materially change the survey. Otherwise state the chosen boundary briefly and proceed. For broad or overloaded terms, explicitly exclude adjacent meanings that would dilute the main story.

## Research before writing

Read `references/research-workflow.md` before conducting a new survey. Use current literature search whenever available because field composition, latest work, and accepted conclusions change over time.

Build an evidence base that contains:

1. one or two field-defining surveys or tutorials;
2. foundational or paradigm-forming papers;
3. representative papers for each major method family;
4. strong empirical, benchmarking, diagnostic, or critical work;
5. recent work that materially changes the map rather than merely adding another model.

Prefer original papers and official project pages. Use secondary sources to discover vocabulary or papers, not as the final basis for technical claims. Do not infer importance from citation count alone.

## Build the field model

Before drafting, answer internally:

- What changed relative to the preceding paradigm?
- What technical object or interface makes the field possible?
- What is the standard end-to-end pipeline?
- Which design choices define the main method families?
- Which tensions explain the field's evolution?
- How are claims usually tested?
- Which conclusions are robust, and which depend on incompatible settings?

Turn these into research questions. Treat each important question as a perspective on the field; do not create separate, redundant `perspectives` and `research questions` taxonomies.

## Write the main survey

Read `references/report-structure.md` and `references/writing-style.md` before drafting the full report.

Use a natural progression such as:

1. What does this direction change?
2. What core object, representation, or mechanism does it rely on?
3. How is that object constructed?
4. How does the standard pipeline work end to end?
5. Why did later method families change particular assumptions?
6. How is the direction evaluated?
7. What does current evidence actually establish?
8. What unresolved questions offer entry points?

Adapt the questions to the field. Explain prerequisites before invoking papers that use them.

### Explain concepts in context

At the first meaningful occurrence of a field-specific term, explain it naturally in one or two sentences. Connect the definition to the current mechanism or consequence. Do not create a detached glossary unless the user explicitly requests one.

For a central concept, normally explain:

1. the concrete problem that requires it;
2. what it is;
3. how it is usually obtained or implemented;
4. a compact example when useful;
5. its role in the full pipeline;
6. the new limitations it introduces.

Do not assume that naming a model, loss, benchmark, bias, or failure mode explains it.

### Keep papers in an evidentiary role

State the field-level claim first, then attach the citation:

> Semantic IDs commonly compress an item representation into a short hierarchy of discrete codes, allowing an autoregressive model to narrow the candidate space token by token. [TIGER]

Avoid:

> TIGER proposes Semantic IDs. LETTER adds collaborative information. OneRec proposes session generation.

Use paper names in the body when a work establishes a turning point, introduces a widely used name, or is necessary to distinguish evidence. Even then, continue explaining the underlying field idea rather than retelling the abstract.

### Preserve continuity

Introduce why the next question follows from the previous one. A limitation should motivate the next family; an empirical contradiction should motivate a diagnostic question. Do not jump from a general definition directly into a sequence of paper methods.

## Add recursive entry-point exploration

Read `references/entry-points.md` when the user asks what remains open, how to enter the field, or when a full survey includes future directions.

Search recursively from established findings toward:

- untested assumptions shared across the field;
- conflicting empirical results;
- diagnostic gaps;
- objectives that are bundled together but may conflict;
- missing links between public benchmarks and deployment;
- mechanisms from adjacent fields that expose a new question.

Return research entry points, not ready-made ideas. Explain the unresolved question and why it follows from the field map. Leave story selection and method construction to `mine-research-ideas`.

## Separate references from the main narrative

End with `参考论文`. For every paper actually used, include:

- title and link;
- publication time and venue;
- `与本 Survey 相关的动机`;
- `核心方法`;
- optionally, `它在领域脉络中的位置` when not already obvious.

Use the official conference or journal name and publication year; include the month when distinguishing rapidly evolving concurrent work is useful. If no formal publication can be verified, label the work `arXiv 预印本, YYYY-MM` rather than guessing a venue or treating a submitted venue as acceptance. If the arXiv date and conference year differ materially, show both. Keep each annotation compact and limited to the part relevant to this survey. Do not reproduce the abstract wholesale.

## Validate the report

Before returning, verify that:

- a newcomer can explain the field's central object and standard pipeline after reading;
- central concepts are explained before dependent methods;
- specialist terms are defined naturally at first use;
- the main text describes paradigms and mechanisms rather than walking through papers;
- transitions explain why each new question appears;
- inline citations support claims without dominating the prose;
- experimental datasets, settings, and metrics are briefly interpretable;
- cross-paper comparisons account for incompatible setups;
- robust conclusions are separated from plausible or contested claims;
- entry points remain questions rather than premature method proposals;
- every cited work appears in the annotated reference section.
- every annotated paper has a verified date and publication venue or an explicit preprint label.
