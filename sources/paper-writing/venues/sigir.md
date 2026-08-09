# SIGIR Style Memory

## Status

- Venue: ACM SIGIR
- Initial track model: full research paper
- Initial exemplar: user-provided, accepted SIGIR 2026 paper on tail-item sequential recommendation
- Contribution type represented: recommendation method paper with empirical evaluation
- Last updated: 2026-08-10
- Current confidence: high for continuity with the user's accepted paper; low for SIGIR-wide generalization until more award, highly cited, and same-type papers are added

This memory paraphrases reusable patterns. It must not reproduce sentences, author information, email addresses, results, or paper-specific technical content from the exemplar.

## Scope boundary

This venue memory records SIGIR submission validity and SIGIR-relative taste. General guidance for Introduction, Method, Experiments, and empirical studies lives in the module memories. The observations below are venue overlays from one accepted exemplar, not universal section rules.

## Hard requirements status

The initial exemplar uses the ACM `acmart` `sigconf` family and a double-column conference layout. Do not treat that local project as sufficient proof of the current official requirements. Before every submission, verify the target year and track from official SIGIR sources, including:

- official template and permitted class options;
- page limits and whether references or appendices count;
- anonymity and author-information rules;
- mandatory sections, statements, artifact policies, and accessibility requirements;
- supplementary-material rules;
- formatting changes that can cause desk rejection.

No unverified page limit or policy should be stored as `official`.

## Initial taste hypotheses

### Document architecture

The exemplar follows a compact ACM method-paper structure:

1. Abstract
2. Introduction
3. Related Work
4. Preliminaries
5. Method
6. Experiments
7. Conclusion

Use this as the default SIGIR method-paper skeleton only when it fits the research. Do not force analysis, dataset, system, or user-study papers into it.

### Story placement

- Establish the application problem quickly and connect it to representation or modeling quality.
- Use a concrete empirical phenomenon early when possible, rather than relying only on an abstract motivation.
- Move from the broad problem to the limitation of the dominant paradigm, then to the limitations of the strongest recent solution family.
- State a small number of technical challenges before introducing the framework.
- Make each top-level method component answer one previously stated challenge.
- Treat training schedules and grouping strategies as supporting mechanisms unless they carry an independent conceptual contribution.
- Repeat the same story in compressed form across title, abstract, Introduction, hero figure, ablation, and conclusion.

### Introduction overlay

The observed paragraph sequence is:

1. define the task and the importance of the learned representation;
2. establish the practical failure mode with an empirical illustration;
3. introduce the promising external signal or new paradigm;
4. categorize representative strategies rather than listing papers chronologically;
5. identify two precise remaining challenges;
6. present the central framework and map mechanisms to challenges;
7. summarize contributions.

Prefer a causal transition between these roles. Do not jump directly from general background to a method inventory.

### Abstract overlay

Use a dense single-paragraph progression:

1. task and concrete problem;
2. why the problem damages the learned representation or system behavior;
3. why the recent solution family is promising;
4. two remaining limitations;
5. framework-level response;
6. mechanism-level summary;
7. datasets/backbones and the bounded empirical conclusion.

Avoid citations, detailed implementation settings, and unsupported adjectives in the abstract.

### Method overlay

- Start with one framework overview and one overview figure.
- Order subsections by the causal or data flow of the method.
- Begin each major subsection by restating the local problem it solves.
- Explain the representation and transformation in prose before or beside equations.
- Define symbols near first use and keep ID, semantic, fused, and output representations visually distinguishable.
- Use lightweight concrete artifacts, such as an input template, when they remove ambiguity about preprocessing.
- End with training/inference and a comparison or discussion that clarifies the distinction from nearby methods.

### Experiment overlay

The exemplar uses a reviewer-readable evidence ladder:

1. setup, datasets, backbones, baselines, metrics, and implementation details;
2. a large overall comparison covering overall and target-group performance;
3. ablation aligned with the named method components;
4. hyperparameter analysis;
5. popularity-group analysis tied to the motivating problem;
6. representation visualization tied to the structural claim;
7. additional backbones for generalization;
8. diversity analysis as an additional practical effect.

Organize result prose around observations and explanations, not a cell-by-cell recital. Keep secondary analyses subordinate to the central claim.

### Figures

- Place a compact problem-and-solution comparison figure early in the Introduction.
- Let the hero framework figure mirror the section structure and distinguish representation types with stable colors.
- Use visual legends to mark frozen/trainable components and different embedding roles.
- Use diagnostic figures to validate the proposed mechanism, not only to decorate the paper.
- Prefer grouped comparisons when the research problem itself concerns item or user groups.

### Tables

- Put dataset statistics in a compact single-column table when possible.
- Use a wide main table for datasets, backbones, overall performance, and target-group performance.
- Use bold for best and underline for second-best consistently.
- Include improvement rows only when the comparison target is unambiguous.
- Make ablation variants correspond directly to named mechanisms.
- Keep captions factual and self-contained; put interpretation in the body.

### Prose tendencies observed

- Prefer direct technical verbs: capture, integrate, align, constrain, establish, mitigate, validate.
- Use explicit causal connectors when explaining a limitation and its consequence.
- Use cautious evidence verbs such as indicate, demonstrate, and validate only when the referenced experiment supports them.
- Keep terminology stable across the problem, challenges, modules, losses, variants, figures, and tables.
- Explain why a baseline behaves differently when the explanation is technically grounded.
- Allow numbered challenges and contribution bullets when they improve reviewer scanning.

### Habits to avoid

- Do not present every implementation component as an equal contribution.
- Do not claim venue-wide preference from this single exemplar.
- Do not copy its sentence patterns, challenge count, or two-module structure mechanically.
- Do not use percentage improvements without a clear denominator and comparison target.
- Do not infer generalization beyond the evaluated datasets, backbones, and settings.
- Do not let auxiliary diversity or visualization results replace evidence for the central accuracy and mechanism claims.

## Memory boundary

This file contains SIGIR evidence only. Patterns observed in the user-provided exemplar remain `single-example` venue hypotheses until corroborated. If the same paper suggests a personal preference, ask the user and store the confirmed result only in the local `write-research-paper` profile; do not add it here.

## Required expansion

Before calling this a SIGIR-wide profile, add:

- current official SIGIR full-paper requirements;
- recent Best Paper and Best Student Paper exemplars;
- highly cited recommendation papers;
- at least one method paper, one analysis paper, and one system or user-centered paper when relevant;
- observations that recur across the exemplar set;
- explicit differences between SIGIR and KDD, WWW, NeurIPS, ICML, and ICLR.

Promote an observation to `venue-supported` only after it recurs across multiple strong, relevant exemplars.
