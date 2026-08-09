# Output Structure

## Default response

Use the paper title as the document title, followed by three primary sections:

```text
1. 引言
2. 核心方法
3. 主要实验
```

Do not use headings such as “这篇论文为什么要做”, “作者做了什么”, or “一句话总结” unless the user requests an informal or compressed version.

## Introduction

Explain the research setting, the concrete limitation or unresolved problem, and the paper's response in connected prose. Usually use two to four paragraphs. Introduce only the background needed to understand the method.

Avoid a separate contribution list when the contributions are already clear from the prose. Add one only when the paper contains several genuinely independent contributions.

## Core method

Organize this section in two layers:

1. Present the complete workflow or data flow first.
2. Explain the important modules in execution or dependency order.

Use a compact text flow when it materially improves understanding. Do not replace the prose explanation with the flow.

Select subsection names from the paper's concepts. Do not force generic labels such as “Module 1” and “Module 2”.

## Main experiments

Briefly explain the benchmark and metrics, then reconstruct one or two tables that most directly test the paper's main claims. Follow each table with a short interpretation.

Do not append exhaustive ablations, hyperparameters, case studies, or secondary experiments unless they are necessary to interpret the main result or requested by the user.

## Ending

End after interpreting the selected evidence. Do not automatically add generic takeaways, recommendations, research ideas, or a long limitations section. Mention an important limitation near the relevant result when it changes the conclusion.
