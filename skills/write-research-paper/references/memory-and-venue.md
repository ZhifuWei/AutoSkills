# Memory and venue calibration

## Keep three stores separate

User-selected exemplar PDFs are an evidence corpus, not a fourth memory store. Preserve them under `writing-reference/` with a catalog. Distill source-tagged candidates from them, then route confirmed personal preferences, reusable module craft, and venue-supported observations to their existing stores without collapsing provenance.

### Personal memory

Store only explicitly confirmed durable preferences in the `write-research-paper` profile inside `.autoskills/requirements.json`. Store compact decisions, not drafts or conversations.

### Module memory

Use bundled module references as adaptable cross-user defaults, not immutable universal templates. Organize patterns hierarchically as `module → submodule → pattern`, such as `Introduction → problem introduction`, `Introduction → contributions`, or `Experiments → ablation`. For each pattern, retain its purpose, suitable conditions, ordering or transition logic, source, scope, and confidence. Also record whether the source omitted, merged, expanded, or relocated the submodule so optional structures do not become mandatory templates. Confirmed personal preferences and current venue exemplars may select, reorder, expand, or suppress these defaults for the active task without overwriting cross-user knowledge. New patterns learned from papers remain source-tagged candidates. Do not modify bundled references during ordinary paper writing; changing Skill knowledge requires an explicit development request.

### Venue memory

Use bundled venue seeds as starting knowledge. When local persistence is useful, cache a dated, source-backed venue profile under `.autoskills/write-research-paper/venues/<venue>-<year>-<track>.md`. This is public venue knowledge, not a second requirements database. Do not place user preferences there.

## Select exemplars

Use a compact, relevant set rather than maximizing count. Prefer:

1. current official instructions and template;
2. recent Best or Outstanding Papers;
3. Oral or Spotlight papers when applicable;
4. highly cited field-defining work, adjusted for publication age;
5. strong papers with the same contribution type;
6. user-selected or user-authored accepted papers for continuity of voice.

Record why each paper was selected. Avoid learning a current venue style only from old high-citation papers or a single method paper.

## Extract venue taste

Compare exemplars for:

- valued problem and contribution types;
- balance among novelty, empirical depth, theory, systems, efficiency, user value, and analysis;
- expected evidence breadth and realism;
- reviewer-facing placement of the central claim;
- page allocation, visual density, and appendix use;
- recurring deviations from cross-venue module defaults.

Label every observation as `official`, `venue-supported`, `paper-type-supported`, or `single-example`, with source, year, and confidence.

## Protect submission validity

For the exact year and track, verify only from official sources:

- template and permitted options;
- page limits and what counts;
- anonymity and conflicts-of-interest instructions;
- mandatory impact, limitation, ethics, reproducibility, or checklist sections;
- supplementary material and appendix rules;
- font, margin, spacing, accessibility, and PDF requirements;
- deadlines and submission-system constraints when relevant.

Never represent an old template or accepted paper as the current rule. Surface any unverified item before final submission.
