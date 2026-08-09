# Venue Style Memory Design

This document defines the evidence and update model for venue-specific paper-writing memory. It is a design source for the future paper-writing Skill, not a universal writing guide. Personal preferences follow [personal-writing-memory.md](personal-writing-memory.md); reusable section craft follows [module-writing-memory.md](module-writing-memory.md).

## Purpose

Keep three venue-knowledge layers separate:

1. official venue constraints;
2. recurring venue-level writing patterns;
3. paper-type-specific patterns within a venue.

Venue memory focuses on submission validity and venue taste: formatting, templates, tracks, page limits, anonymity, required statements, desk-reject risks, reviewer priorities, contribution preferences, and venue-relative presentation tendencies. Do not use it as the general guide for writing every section.

Do not store personal writing preferences or generic module craft in venue memory. Do not infer a venue-wide rule from one paper. Store single-paper observations as hypotheses until supported by additional strong exemplars.

## Calibration workflow

1. Confirm venue, year, track, paper type, and target language.
2. Read the official call, template, page policy, checklist, and formatting rules.
3. Ask whether the user has preferred exemplar papers.
4. Build a compact exemplar set with explicit selection reasons:
   - recent Best or Outstanding Papers;
   - Oral or Spotlight papers when the venue uses those labels;
   - highly cited representative papers;
   - strong papers with the same research and contribution type;
   - user-authored accepted papers when the user wants continuity of voice.
5. Extract venue evidence at three levels:
   - hard submission and formatting requirements;
   - recurring reviewer-facing taste and contribution priorities;
   - venue-specific overlays on module writing, figures, and tables.
6. Separate observations into:
   - `official`: directly required by the venue;
   - `venue-supported`: repeated across multiple strong exemplars;
   - `paper-type-supported`: repeated only in a contribution subtype;
   - `single-example`: observed in one paper and not yet generalized.
7. Show the resulting style contract to the user before applying it.
8. Apply the contract while preserving technical meaning and evidence boundaries. Never imitate or reuse source sentences.
9. After revision, check the manuscript against the contract and report meaningful deviations.
10. Update memory with sources, dates, confidence, and user confirmation. Never silently promote a one-task choice into a durable preference.

## Memory record

Each venue memory should contain:

```yaml
venue: SIGIR
track: full-paper
years_covered: []
last_checked: YYYY-MM-DD
official_sources: []
exemplars:
  - title: ""
    year: 0
    distinction: best-paper|oral|high-citation|same-type|user-accepted
    contribution_type: method|system|dataset|analysis|theory
observations: []
open_questions: []
```

Every observation should state its evidence class and confidence. Refresh official rules for every new submission year. Recalibrate venue taste when the memory is old, the track changes, or the paper type differs substantially from the exemplar set.

## Application contract

Before drafting, produce a short venue contract covering:

- central story and contribution type;
- section plan and page budget;
- desk-reject-sensitive requirements;
- venue taste and contribution priorities;
- venue-specific module overlays;
- which rules are official, venue-supported, paper-type-supported, or provisional.

Venue memory informs writing; it does not override personal memory, the paper's evidence, or the official current-year rules. When the two memories conflict, present the conflict and let the user decide for the current paper.
