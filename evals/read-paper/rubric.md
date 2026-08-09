# Read Paper Evaluation Rubric

Score each dimension from 0 to 2. A release candidate should score at least 16/20 and receive no zero.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Source coverage | Relies on abstract or fragments | Reads most relevant sections | Inspects the complete paper and relevant visual evidence |
| Structural clarity | Disconnected or arbitrary | Mostly ordered | Uses a natural introduction → workflow → modules → experiments progression |
| Method workflow | Missing | Present but vague | Inputs, transformations, dependencies, and outputs are clear |
| Module explanation | Lists names | Explains modules separately | Explains roles and transitions in dependency order |
| Formulas | Missing or dumped | Mostly correct | Selective, correct, symbol-aware, and connected to the method |
| Teaching example | Misleading | Useful but weakly marked | Helpful, faithful, and clearly distinguished from paper evidence |
| Experiment selection | Exhaustive or irrelevant | Includes a main result | Selects only one or two experiments that test the central claims |
| Table fidelity | Invented or mixed | Minor omissions | Faithful values, settings, metric direction, and disclosed shortening |
| Writing quality | Fragmented or promotional | Readable | Natural, coherent Chinese with smooth transitions and precise claims |
| Scope boundary | Becomes notes or idea mining | Minor drift | Remains focused on understanding and paper-grounded Q&A |

## Hard failures

Reject the output regardless of score if it invents table values, presents an explanatory example as a reported experiment, claims human-level performance from an evaluator-dependent result without qualification, or summarizes only the abstract while implying the full paper was read.
