# Learning from writing exemplars

Use this workflow when the user supplies papers to shape future writing.

## Preserve and catalog the source

1. Keep the original authorized PDF under `writing-reference/` using the paper title as its filename.
2. Record title, authors, year, venue, paper type, intended learning role, source URL, source version, and availability in `writing-reference/catalog.md`.
3. Verify that the file is a readable PDF and inspect its layout. Never leave an HTML error page with a `.pdf` suffix.
4. Distinguish a final published version from an arXiv or accepted-manuscript version. Do not infer journal layout or journal-specific style from an earlier conference or preprint version.

## Analyze module craft

For each relevant section, extract:

- section purpose and paragraph-role sequence;
- how each module and submodule orders its content—for example Introduction background, problem introduction, empirical motivation, method preview, and contributions; or experimental setup, main results, ablation, diagnostics, robustness, and efficiency;
- how evidence, examples, figures, and tables make the problem observable;
- how principal and supporting mechanisms are separated;
- how method subsections follow causal or data-flow order;
- how experiment questions map to claims and explanations;
- what the paper omits, compresses, or moves to supplementary material.

Store a pattern at the narrowest supported scope: submodule, module, contribution type, venue, or single example. Record whether a submodule is required, optional, merged with another role, or moved elsewhere in the paper. Require recurrence across several suitable papers before calling it cross-paper or venue-supported.

Do not use this pass to generate or rank paper stories. Story discovery and Narrative Contract formation belong to `story-development.md`. An Introduction analysis may record its paragraph sequence and transitions, but it should not promote the source paper's central story into a reusable story template.

## Analyze native English expression

Study expression as a system, not as a phrase bank:

- technical verbs and their natural objects;
- conventional collocations for motivation, limitation, method, evidence, and comparison;
- causal, contrastive, and additive transitions;
- old-to-new information flow within and across sentences;
- subject choice, active/passive balance, and distance between actor and action;
- claim strength, hedging, uncertainty, and evidence verbs;
- sentence length, clause depth, parallelism, and paragraph rhythm;
- terminology, acronym, and notation consistency.

Extract reusable semantic frames such as `limitation -> consequence`, `observation -> interpretation`, or `mechanism -> intended behavior`; do not store or reproduce distinctive source sentences. Generate fresh wording for the current paper.

Treat a user-selected high-quality corpus as a positive source of English style. Learn recurring verb-object choices, information flow, transitions, claim calibration, and sentence rhythm before considering isolated corrections. Do not turn exemplar analysis into indiscriminate proofreading. When an expression appears unusual, preserve the source wording in the audit trail, distinguish author-specific style from broadly reusable usage, and flag it only when reliable dictionaries or broader academic usage provide sufficient contrary evidence.

## Turn observations into preferences

Record each candidate with:

```text
Pattern
Scope
Source papers and sections
Positive or negative example type, paraphrased
Reason it helps
Confidence
Conflicts or counterexamples
Proposed destination
```

Possible destinations are:

- personal memory for explicitly confirmed voice and interaction preferences;
- a module reference for reusable section craft;
- venue memory for corroborated venue-specific taste;
- the exemplar corpus notes when evidence remains provisional.

Show the user a compact proposal before updating any durable preference. Never treat source selection alone as approval of every observed habit.

## Apply learned expression

When drafting English, first preserve the confirmed technical meaning, then realize it through natural academic English. Do not translate Chinese syntax word by word and do not imitate an exemplar sentence by sentence. After drafting, check collocations, information flow, transition necessity, claim strength, and consistency with the confirmed module-level preferences.
