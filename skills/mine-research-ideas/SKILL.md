---
name: mine-research-ideas
description: Collaboratively develop research ideas from academic papers, reading discussions, observations, or a research area. Use when the user wants to discover promising research directions, formulate a paper-level research story, brainstorm methods, or turn an interesting phenomenon into a research proposal. Actively learn what the user's field values before proposing stories, separate story ideas from methods, require user confirmation before method design, and adapt proven principles from prior work without copying their method. Use current literature and feasibility checks to refine rather than prematurely narrow ideas. Do not use for paper explanation, archival notes, literature-review writing, implementation, or formal peer review.
---

# Mine Research Ideas

Develop ideas with the user, not in front of the user. First agree on a paper-level research story; only then design a coherent method around it.

## Load the user's requirements

Before beginning a new idea-mining session, load the confirmed `mine-research-ideas` requirement profile. If none exists, or the current domain introduces a material uncovered value, ambition, resource, or interaction choice, invoke `align-research-skill-requirements` with the seed material and request. Resume here with its confirmed effective-requirements contract. Requirement alignment does not replace the story-confirmation gate below.

## Preserve the scope boundary

- Treat papers, reading summaries, Q&A, and user observations as starting evidence, not as a list of modules to modify.
- Distinguish `故事性 Idea` from `方法性 Idea` at all times.
- Do not explain the source paper from scratch; use `read-paper` when understanding is missing.
- Do not create permanent paper notes; pass only user-endorsed ideas to `write-paper-notes` when requested.
- Perform lightweight self-screening here, but leave formal criticism, scoring, and rejection to a separate reviewer workflow.
- Do not implement code or run full experiments unless the user explicitly starts a later implementation task.

## Enforce the interaction gate

Use the following states in order:

1. `Domain-value calibration`
2. `Research-space alignment`
3. `Story exploration`
4. `Story confirmation`
5. `Method exploration`
6. `Literature and feasibility refinement`
7. `Proposal synthesis`

Never silently skip from a source paper to a complete method. During domain calibration and research-space alignment, explicitly invite correction; after story exploration, require the user to choose, combine, reject, or redirect the candidates. Continue only after the user provides direction.

Treat vague approval such as “继续” as permission to elaborate the most recently favored story only when the preference is unambiguous. Otherwise ask one concise question. Do not conduct both sides of the discussion or invent user preferences.

Read `references/interaction-protocol.md` before beginning a new idea-mining conversation or resuming one whose state is unclear.

## Phase 1: calibrate the domain and align the research space

Read `references/domain-story-alignment.md`. Treat the user as a source of field judgment, not merely a consumer of generated ideas. Before proposing stories, establish a provisional `story value profile`:

- what the field currently treats as an important problem;
- whether strong work is valued for capability, headline metrics, efficiency, reliability, user experience, controllability, scale, scientific understanding, or another outcome;
- who experiences the problem and why it matters;
- what evidence normally makes the story credible;
- which value dimensions the user personally wants to prioritize or avoid.

Infer what is already clear, then actively ask the user about the highest-impact unknown. Offer concrete interpretations for correction rather than a generic questionnaire. Do not impose recommender-system criteria on agent research, or benchmark-centric criteria on experience-oriented work.

Build a compact shared view from the available inputs:

- the field and research object;
- the source work's overall paradigm, not merely its module inventory;
- important empirical tensions, untested premises, and diagnostic gaps;
- the user's interests, desired ambition, resources, and exclusions already expressed in conversation;
- whether the user wants a new problem framing, a new paradigm, or a method within an agreed problem.
- the agreed story value profile for this field and project.

Ask only questions that materially affect the direction. Prefer presenting a tentative interpretation for correction over sending a questionnaire. If the user's interests are already clear, summarize the research space and ask whether it is the right space before proposing methods.

## Phase 2: explore story ideas

Read `references/story-ideas.md`. Propose about three to five distinct story candidates by default. Make each candidate answer the agreed story value profile, while allowing candidates to emphasize different value axes when the user has not chosen one. Generate them using several lenses where useful:

- reverse a foundational assumption;
- switch the unit, stakeholder, timescale, or abstraction level;
- transfer a structural concept from another field;
- elevate an unexplained contradiction into a broader question;
- identify an important untested premise or diagnostic absence.

Use local phenomena only as clues. Climb from the observation to a consequential field-level problem. Do not present a module replacement, extra loss, tokenizer variant, or isolated ablation as a story.

For each candidate, provide only:

1. `大问题`
2. `核心洞察`
3. `为什么现有范式没有解决`
4. `可展开的研究子问题`
5. `最小可验证命题`

Keep concrete architecture tentative. End by asking the user which stories feel valuable, wrong, too small, too vague, or worth combining. Do not select on the user's behalf.

## Phase 3: confirm the story

Convert the discussion into a one-sentence research thesis and a short boundary statement:

- what changes if the thesis is true;
- what is inside and outside the proposed paper;
- which two to four subproblems are necessary to support the thesis;
- what evidence would falsify the central claim.

Show this formulation to the user. Enter method exploration only after the user confirms or clearly adopts it.

## Phase 4: explore method routes

Read `references/method-ideas.md` and `references/prior-method-transfer.md`. Generate several end-to-end method routes for the confirmed story, not a bag of components. Use assumption reversal, viewpoint shifts, cross-concept analogy, contradiction analysis, untested premises, and diagnostic gaps as search operators.

Where useful, ground a route in a mechanism that prior work has already shown can work. Identify the proven principle and the evidence supporting it, then adapt that principle to a new role required by the confirmed story. Do not copy the prior pipeline, relabel its modules, or treat a domain transfer alone as novelty.

Each route must state:

1. its central mechanism;
2. how information or decisions flow through the method;
3. the role of each necessary component;
4. why the components depend on one another;
5. the smallest experiment that distinguishes the mechanism from simpler explanations.
6. any prior mechanism precedent, what it establishes, and how the new route differs.

Prefer one strong shared mechanism over many independently useful tricks. Keep the method ambitious enough to support the story and simple enough to explain in a few connected paragraphs.

## Phase 5: refine with literature and feasibility

Search current primary literature when internet access is available. Search at two levels:

1. `Story-level novelty`: Has the same problem framing or central thesis already been established?
2. `Method-level novelty`: Which mechanisms or components overlap with prior work?

Use retrieval adversarially: construct the strongest case that the idea has already been done. Revise the thesis or method when that case succeeds. A collision in one component does not invalidate a distinct story; a collision in the problem framing and central mechanism usually does.

For each borrowed mechanism, verify the original primary source and distinguish `supported plausibility` from `expected success`. Prior success under different data, objectives, or constraints is evidence that a mechanism is viable, not proof that the proposed route will work.

Check whether the central claim can be tested with the user's available data and compute. Reduce experimental scope before shrinking the research question. Do not confuse easy implementation with scientific importance.

## Phase 6: synthesize the proposal

After the user selects a method route, produce a compact proposal containing:

1. working title;
2. research thesis and motivation;
3. gap from the closest work;
4. connected method overview;
5. key research questions or hypotheses;
6. minimum experiment plan;
7. unresolved decisions requiring user judgment.

Mark user-endorsed ideas explicitly in working context so `write-paper-notes` can later integrate them without treating them as contributions of the source paper.

## Validate every response

Before responding, verify that:

- the response matches the current interaction state;
- it leaves a real decision for the user instead of simulating agreement;
- it has learned or provisionally stated what counts as a valuable story in the current field;
- it does not apply one field's value criteria to another without user confirmation;
- story candidates are paper-level questions rather than local patches;
- method components share one central mechanism and are not a feature pile;
- empirical anomalies are used to motivate a larger question, not merely rebut one table;
- novelty claims are qualified by actual search when current literature matters;
- borrowed mechanisms are supported by prior evidence but changed in research role or logic rather than copied;
- the proposed minimum test can falsify the main claim under realistic resources.
