# Survey Research Direction Evaluation Rubric

Score each dimension from 0 to 2. A release candidate should score at least 20/24 and receive no zero.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Scope boundary | Topic remains ambiguous or sprawling | Boundary is implied | Operational definition and important exclusions are clear |
| Literature coverage | Relies on a few convenient papers | Covers foundations and several families | Covers foundations, families, diagnostics, benchmarks, and meaningful recent shifts |
| Bibliographic recency | Omits or invents dates or venues | Most metadata is present | Every paper has a verified date and venue or an explicit preprint label |
| Field-first organization | Walks paper by paper | Mixed paper and question structure | Research questions and mechanisms fully drive the main narrative |
| Core concept explanation | Names terms without explanation | Gives partial definitions | Explains need, meaning, construction, pipeline role, example, and limitations |
| Terminology integration | Glossary dump or unexplained jargon | Most terms defined | Specialist terms are explained naturally at first meaningful use |
| Standard pipeline | Missing or fragmented | Main stages are present | Inputs, transformations, inference, outputs, and dependencies form a coherent whole |
| Method evolution | Chronological list only | Some motivations connect families | Each family follows from a clear tension or unresolved question |
| Experimental literacy | Lists datasets or metrics | Gives basic meanings | Explains task setup, metric meaning, comparison constraints, and missing evidence |
| Evidence discipline | Unsupported or exaggerated claims | Citations mostly support claims | Primary evidence is precise and robust, limited, and contested findings are separated |
| Entry points | Generic future-work list or complete ideas | Some relevant questions | Consequential questions are recursively derived without premature method design |
| Writing quality | Abrupt, repetitive, or AI-like | Generally readable | Natural Chinese, smooth causal transitions, selective detail, and coherent paragraphs |

## Hard failures

Reject the output regardless of score if the main body is a sequence of paper abstracts, central terminology remains unexplained, citations are fabricated, an unverified submission is presented as an accepted paper, incompatible experimental results are directly ranked without qualification, or the survey silently turns open questions into a complete research proposal.
