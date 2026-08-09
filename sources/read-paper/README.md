# Read Paper design sources

This directory records design provenance and is not loaded by the runtime skill.

| Project or style | Adopted element | Decision |
|---|---|---|
| ChatPaper | Background-to-method-to-experiment reading progression | Primary structural influence, adapted to `引言 / 核心方法 / 主要实验` |
| PaperQA2 | Evidence-grounded answers and source localization | Used for follow-up Q&A |
| llm-for-zotero | Interactive explanation of formulas, figures, and selected passages | Used for conversational continuation |
| GPT Academic | Broad coverage of long papers | Used as a coverage safeguard, not as the output style |
| Fabric | Extremely concise fixed headings | Not adopted because it removes too much method detail |
| PapersGPT | Quick entry questions | Optional future interface idea, not part of the core response |

The output preferences are original project requirements: natural Chinese transitions, workflow-first method explanation, selective formulas, and only one or two central experiment tables.
