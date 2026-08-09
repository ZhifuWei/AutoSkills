# Conversation and Idea Integration

## Integrate meaning, not transcript form

Convert useful discussion into polished note content:

| Discussion content | Note destination |
|---|---|
| Clarification of prior work or motivation | 研究动机 |
| Explanation of workflow, module, or formula | 核心方法 |
| Clarification of benchmark, task level, subset, or metric | 主要实验 setup |
| Correction of result interpretation | Immediately after the relevant table |
| Important uncertainty that changes a claim | The affected paragraph |
| Endorsed research idea | 延伸思考与研究 Idea |

Never write `用户问`, `回答`, `Q`, `A`, or “在讨论中我们发现”. The finished note should remain readable without access to the conversation.

## Decide what represents the user's understanding

Include:

- explicit user corrections;
- explanations the user accepted or continued to build upon;
- distinctions necessary to avoid a demonstrated misunderstanding;
- conclusions the user explicitly endorsed;
- unresolved questions that materially affect the associated explanation.

Exclude:

- every assistant response by default;
- abandoned tangents;
- speculative statements the user did not engage with;
- claims the user rejected;
- earlier explanations superseded by later corrections.

Do not attribute an assistant-generated inference to the user merely because it appeared in the conversation.

## Add research ideas conditionally

Create `## 延伸思考与研究 Idea` only when an idea discussion occurred and the user regarded at least one idea as high quality or worth retaining. Introduce the section with one short statement that it contains reading-derived extensions rather than claims from the original paper.

Use this structure:

```markdown
## 延伸思考与研究 Idea

> 本节来自阅读后的延伸讨论，不属于原论文提出的方法或实验结论。

### Idea：方向名称

**动机**

说明现有方法的具体不足，以及为什么值得解决。

**方法设想**

说明解决角度、主要模块和大致流程。默认不要求精确公式。

**待验证问题**

只在存在重要不确定性或实验问题时添加；没有时省略。
```

Do not add a separate `预期价值` field. Its meaningful content should already be expressed in the motivation.

Do not preserve every brainstorm. Exclude ideas that were merely suggested by the agent, rejected by the user, found to duplicate the paper, or too vague to contain both a motivation and rough method.

## Handle conflicts

When the paper, initial explanation, and later discussion conflict:

1. prefer verified paper facts for factual claims;
2. use the user's correction when it concerns note preference or intended interpretation;
3. replace a proven earlier error rather than narrating the correction history;
4. preserve uncertainty locally when the source itself is inconsistent.
