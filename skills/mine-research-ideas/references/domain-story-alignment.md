# Domain Story Alignment

## Build a story value profile with the user

Before generating stories, learn how significance is judged in the current research community and by this user. Establish only the dimensions that affect the next decision.

Use five prompts internally:

1. `Target value`: What improvement would make the work matter - capability, metrics, efficiency, reliability, experience, control, scale, understanding, or something else?
2. `Stakeholder`: Who directly experiences the limitation - end user, model developer, platform, researcher, operator, or another party?
3. `Basic problem`: What recurring obstacle prevents the target value, beyond one paper's implementation?
4. `Convincing evidence`: What result would make this community believe the claim?
5. `User taste`: What kinds of contributions does the user want to pursue or avoid?

Do not ask all five as a form. Infer from papers and conversation, present a provisional profile, and ask about the largest uncertainty.

## Adapt to domain conventions

Potential value axes include:

- `Capability`: enables tasks or settings previously not handled;
- `Quality`: improves an accepted outcome metric substantially or consistently;
- `Efficiency`: reduces training data, compute, latency, memory, interaction, or engineering cost;
- `Reliability`: improves robustness, reproducibility, safety, calibration, or failure recovery;
- `Experience`: reduces user effort or improves satisfaction, transparency, and control;
- `Scale`: remains effective under larger catalogs, longer horizons, more agents, or changing environments;
- `Understanding`: reveals a mechanism, invalid assumption, or diagnostic distinction that changes future design.

Treat these as prompts, not a checklist. Different subfields and venues weight them differently.

### Agent research examples

Ask whether the central value is new autonomous capability, success rate, long-horizon reliability, tool-use cost, latency, human-agent interaction, controllability, or scientific understanding of agent behavior. Determine whether evidence should be task completion, failure analysis, interaction study, cost-quality frontier, or deployment behavior.

### Recommender-system examples

Ask whether the central value is offline ranking quality, real user experience, diversity or satisfaction, cold start, long-tail behavior, serving efficiency, catalog scale, or business constraints. Do not infer user benefit from Recall or NDCG alone when the story is about experience.

## Produce a compact alignment statement

Before story exploration, state:

> For this project, I currently understand a valuable story as one that improves **[target value]** for **[stakeholder]** by addressing **[basic problem]**, and would need **[evidence]** to be convincing. You appear to prefer **[research taste]**. Which part should I correct?

If the user cannot specify the field norm, offer two or three plausible profiles and explore their consequences. Do not fabricate consensus.
