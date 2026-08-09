# AI-Researcher regression target

This is a behavioral target rather than text that should be copied verbatim.

## Expected shape

The answer begins with a concise `引言` that introduces the end-to-end research setting and Scientist-Bench without using an informal “为什么要做” heading. It then explains the method in this order:

1. the complete literature → idea → implementation → validation → documentation pipeline;
2. literature and code joint analysis;
3. divergent-convergent idea generation;
4. Code Agent and Advisor Agent refinement cycles;
5. hierarchical paper writing.

A small graph-recommendation example may trace concepts such as graph encoding, sampling, loss, code implementation, and Advisor feedback. It must be labeled as an explanatory example rather than a paper experiment.

The experiment section briefly defines Scientist-Bench, Level 1 versus Level 2, Completeness, Correctness, and the -3 to +3 paper comparison rating. It then presents only:

- implementation quality across Claude/GPT-4o and task levels;
- AI-generated versus human-paper quality across evaluator models.

The interpretation emphasizes that executable code is not necessarily a faithful implementation and that the estimated human-comparable rate is unstable across LLM judges.

## Required factual anchors

- Scientist-Bench contains 22 papers across four reported domains.
- Claude-series completeness on the full benchmark is 93.8%, with mean correctness 2.65/5.
- On the balanced subset, Claude-series and 4o-series completeness are 87.5% and 50%; correctness is 2.75 and 1.0.
- Level-2 completeness is 100%, while correctness decreases from 2.5 in Level 1 to 2.25 in Level 2.
- Table 2 overall average ratings are negative for every listed judge.
- Table 2 comparable percentages range from 13.64% to 81.82%, so the conclusion must acknowledge evaluator sensitivity.

## Style target

Use connected explanatory paragraphs, descriptive subsections, one compact workflow, selective formulas, faithful Markdown tables, and short post-table interpretations. Do not append a generic summary, exhaustive ablations, idea mining, or note-taking metadata.
