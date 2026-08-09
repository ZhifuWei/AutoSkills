# Module Writing Memory Design

This document defines reusable knowledge for writing individual paper modules. It sits between personal preferences and venue-specific requirements.

## Scope

Maintain one memory for each major module:

- title and abstract;
- Introduction;
- Related Work;
- preliminaries and problem formulation;
- method;
- experiments;
- empirical or diagnostic study;
- conclusion, limitations, and appendix;
- figures, tables, captions, equations, and transitions.

Module memory answers “how this part of a strong AI/ML paper works.” It may learn from excellent papers across venues and from repeated user feedback, but must preserve provenance.

## Evidence layers

Keep module knowledge separated inside each record:

- `cross-venue`: recurring practice across strong AI/ML papers;
- `paper-type`: practice specific to method, system, dataset, theory, or empirical-analysis papers;
- `venue-overlay`: a variation observed for a particular venue;
- `user-overlay`: a confirmed personal preference applied at task time;
- `single-example`: a candidate pattern from one paper.

Do not copy a user overlay into the cross-venue base. Do not turn a venue overlay into a universal rule.

## Learning workflow

1. Select the target module and contribution type.
2. Collect the corresponding sections from strong, relevant papers rather than analyzing only full papers globally.
3. Record each paragraph’s role, the transitions between roles, claim density, evidence anchors, equation or visual placement, and section ending.
4. Compare several exemplars and extract recurring moves.
5. Test whether the pattern is cross-venue, paper-type-specific, venue-specific, or only a single example.
6. Present newly inferred personal patterns for confirmation before storing them in personal memory.
7. Update the module memory with sources, dates, confidence, and counterexamples.

## Application workflow

For the current section, merge without collapsing the durable stores:

1. load the relevant module memory only;
2. apply official venue constraints;
3. apply the current task and paper story;
4. overlay confirmed personal preferences;
5. overlay venue taste where supported;
6. draft a paragraph-role outline;
7. write or revise the section;
8. reverse-outline the result and check claim-evidence alignment.

## Conflict policy

- Official venue rules always control submission validity.
- The paper’s evidence controls what can be claimed.
- Explicit task instructions control the current manuscript.
- Personal preference controls voice unless it conflicts with a hard rule.
- Venue taste can suggest a tradeoff but cannot silently override personal preference.
- Cross-venue module knowledge supplies the default when no stronger constraint exists.

## Initial module files

- [modules/introduction.md](modules/introduction.md)
- [modules/method.md](modules/method.md)
- [modules/experiments.md](modules/experiments.md)
- [modules/empirical-study.md](modules/empirical-study.md)

Add other modules only when their reusable guidance is developed and tested.
