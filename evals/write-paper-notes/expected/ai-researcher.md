# AI-Researcher note regression target

The note should use `基本信息 / 研究动机 / 核心方法 / 主要实验` as its main structure.

The motivation must not claim that every earlier system handled only one research stage. It should distinguish single-stage tools from early end-to-end systems, then identify AI-Researcher's emphasis on alignment among concepts, formulas, code, experiments, and documentation.

The method should explain the complete pipeline before the major agents. Each ordinary agent should be summarized by its role and at most two or three defining responsibilities rather than an exhaustive capability list. Closely related checks should be merged into natural prose. Preserve the explanation that executable code and faithful implementation are different outcomes without enumerating every possible implementation failure.

The experiment setup should explain:

- a benchmark item uses reference papers, an optional research instruction, and datasets;
- Level 1 provides a research problem but not the target method;
- Level 2 removes the research instruction and requires problem discovery;
- balanced subset is a controlled sampling choice rather than a third task level;
- the exact balanced-subset composition is not disclosed;
- the paper inconsistently reports five versus six Level-2 tasks.

The note should choose the strongest central experiment first. It may include both implementation quality and AI-versus-human research quality only if it treats them as two independent core claims of the paper; otherwise retain the more important one and summarize the secondary result in prose. Explain only the task and metric distinctions needed to read the selected table or tables, then use one short interpretation paragraph per table. Interpret Comparable as rating at least `-1`, not proof of full human parity.

Do not add a separate personal-understanding section, evidence log, limitations inventory, Q&A transcript, or Idea section.
