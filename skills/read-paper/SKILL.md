---
name: read-paper
description: Read and explain academic papers from PDFs, URLs, arXiv pages, or supplied text. Use when the user wants to understand a paper through a coherent first-pass explanation of its introduction, method workflow, modules, essential formulas, and one or two main experiments, or wants follow-up questions answered from paper evidence. Do not use to create archival paper notes, mine research ideas, write a literature review, or merely extract PDF text.
---

# Read Paper

Help the user understand a paper rather than merely compressing it. Produce a coherent initial explanation, then support evidence-grounded follow-up questions.

## Load the user's requirements

Before a full first-pass explanation, load the confirmed `read-paper` requirement profile. If none exists, or this paper introduces a material uncovered choice or conflict, invoke `align-research-skill-requirements` with the paper context and request. Resume here with its confirmed effective-requirements contract. For a narrow follow-up question, use the existing profile and answer directly unless a genuine conflict blocks the response.

## Preserve the scope boundary

- Explain what the paper studies, how the proposed method works, and what the main results establish.
- Do not turn the response into permanent paper notes; that belongs to `write-paper-notes`.
- Do not propose follow-up research ideas; that belongs to `mine-research-ideas`.
- Do not decide whether the paper is worth reading unless the user explicitly asks.
- Do not force a summary when the user asks a narrow question. Answer the question directly from the paper.

## Read the source before explaining it

1. Inspect the complete paper, not only its abstract or introduction.
2. Recover section structure, formulas, figures, tables, captions, footnotes, and appendix material when relevant.
3. Identify the central problem, method pipeline, module dependencies, and experiments that directly test the main claim.
4. Track page or section locations for claims likely to require evidence in follow-up questions.
5. Distinguish paper statements from your explanatory examples and inferences.

If the PDF is scanned, visually complex, or poorly extracted, render relevant pages and inspect them visually. Never invent unreadable table values or formulas.

## Generate the initial explanation

Read all five reference files before producing a full first-pass explanation:

- `references/output-structure.md`
- `references/method-guide.md`
- `references/experiment-guide.md`
- `references/writing-style.md`
- `references/qa-guide.md`

Use this default order:

1. Title
2. 引言
3. 核心方法
4. 主要实验

Adapt subsection names to the paper. Preserve the conceptual order of the source instead of mechanically filling headings.

Before answering, verify that the explanation:

- introduces the complete method workflow before individual modules;
- explains how adjacent modules connect;
- includes only formulas necessary for understanding the method;
- distinguishes illustrative examples from experiments reported by the paper;
- reproduces only one or two main result tables by default;
- briefly defines the benchmark, comparison setting, and metric direction;
- reports limitations or uncertainty when they materially change the interpretation;
- reads as continuous prose rather than disconnected bullet fragments.

## Continue with paper-grounded Q&A

After the initial explanation, answer at the depth implied by the user's question. Expand a module, formula, table, assumption, or limitation without repeating the entire summary. Cite sections or pages when useful, and state clearly when an answer requires inference or outside knowledge.

## Handle missing or unsuitable evidence

- Ask for the paper or an accessible source if the content is unavailable.
- State that a value is unreadable instead of reconstructing it from guesswork.
- If the paper has no conventional experimental table, select the one or two strongest evidence artifacts, such as a theorem, qualitative figure, case study, or human evaluation.
- If a survey or position paper has no proposed method, replace the method section with the paper's taxonomy or argument structure while keeping the explanation coherent.
