# Recursive Entry-Point Exploration

Treat this as a bounded continuation of the survey, not an idea generator.

## Search loop

For each central mechanism:

1. State the assumption that makes it work.
2. Search for empirical tests, counterexamples, and diagnostic analyses of that assumption.
3. Identify whether failures are local implementation problems or field-level tensions.
4. Follow the strongest tension into one additional literature branch.
5. Stop when the branch yields only method variants rather than a new understanding of the problem.

## Productive lenses

- **Untested assumption:** a claim repeated as motivation but rarely measured directly.
- **Conflicting evidence:** comparable studies reach different conclusions.
- **Diagnostic gap:** aggregate metrics improve, but the mechanism remains unverified.
- **Bundled objectives:** one representation or module is expected to serve incompatible roles.
- **Benchmark-to-deployment gap:** public evaluation omits dynamics, scale, latency, feedback loops, or human outcomes.
- **Boundary shift:** an adjacent field reveals that the current unit of analysis is too narrow.

## Output format

For each entry point provide:

1. `未解决的问题`;
2. `它从当前领域结构中的哪里产生`;
3. `已有证据为什么还不足`;
4. `建议继续阅读或检索的相邻主题`.

Do not supply a named architecture, a collection of modules, or a claim of novelty. If the user chooses an entry point and wants a paper-level story, invoke `mine-research-ideas` in a later step.
