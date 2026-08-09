# Personalized Paper Note Specification

## 1. 基本信息

Keep this compact. Include only known, useful fields such as title, authors, venue, year, paper link, code link, and topic tags. Omit unknown fields instead of inserting placeholders. Do not translate and repeat the full abstract by default.

## 2. 研究动机

Use a small portion of the note to explain:

- the concrete research setting;
- the limitation, gap, or underexplored opportunity;
- what direction the paper takes in response.

Integrate any discussion that corrected an oversimplified comparison with prior work. Avoid promotional contribution lists and generic statements about importance.

## 3. 核心方法

This is normally the most detailed section, but detail must serve recall and understanding. A durable note is a synthesis, not a compressed restatement of every sentence in the paper or reading conversation.

### Overall flow first

Explain inputs, transformations, module order, dependencies, training or optimization, and outputs. Use a compact flow diagram when helpful, but accompany it with prose.

### Modules second

Explain each important module in execution or dependency order. State its main role, retain only two or three responsibilities that define how it contributes to the overall method, and explain its connection to adjacent stages when that connection is not already obvious.

Do not reproduce every capability, check, filtering criterion, sub-agent action, or implementation step. Combine related responsibilities into a natural sentence. For example, summarize an Advisor Agent as checking implementation fidelity, interpreting experimental feedback, and guiding revision; do not list every possible check it may perform.

Use longer lists only when the items are themselves the paper's central technical components and removing one would distort the method. Otherwise prefer coherent prose.

### Formulas and examples

Include formulas necessary to preserve the method's central mechanism, objective, or update rule. Define important symbols and connect each formula to the workflow.

Use a simple example when it materially improves recall. Clearly identify examples not reported by the paper. Do not invent experimental evidence.

## 4. 主要实验

Default to the single experiment that most directly evaluates the paper's central claim. Add a second table only when it evaluates another equally important and independent claim that the first table cannot establish. Never target two tables merely because the allowed range is one or two.

Before the tables, explain in one or two sentences:

- what the benchmark or dataset measures;
- the compared settings;
- the metric meaning and direction.

Reconstruct central results as Markdown tables. Keep the proposed method and important comparison settings. Disclose focused shortening when rows, datasets, or metrics are omitted. Follow each table with a concise interpretation that already incorporates relevant clarifications from the reading discussion.

Keep the experiment section compact. Explain only the task divisions and metrics needed to read each selected table; omit every judge, repeat count, filtering step, and secondary research question unless it changes the conclusion. Use one short interpretation paragraph per table, avoid explaining the same distinction twice, and merge minor qualifications into the sentence whose conclusion they affect.

Do not add a standalone evidence log, page-reference list, exhaustive ablation collection, or generic limitations section. Mention a qualification locally only when it changes how a result should be understood.

## 5. 延伸思考与研究 Idea

Omit this entire section unless qualifying ideas were discussed and endorsed. Follow `conversation-and-ideas.md` when it is present.

## Style

- Write natural, connected Chinese for an AI graduate student.
- Prefer prose for explanation and tables for repeated numeric comparisons.
- Demonstrate editorial judgment: retain the method backbone and decisive results, compress supporting detail, and remove information that does not improve later recall.
- Use descriptive headings rather than mechanical template labels.
- Keep terminology consistent.
- Avoid lists longer than three items unless the items are central components that cannot be merged without losing meaning.
- Integrate personal understanding throughout the relevant sections.
- Do not add `个人理解与判断`, `Q&A`, `局限与证据边界`, or `一句话总结` by default.
