# AutoSkills

AutoSkills 是一组面向 AI 科研工作流的可复用 Agent Skills。目前聚焦需求对齐、方向调研、论文阅读、个性化笔记和研究 Idea 挖掘，并将不同任务解耦。

## Skills

| Skill | 目标 | 主要输出 |
|---|---|---|
| `survey-research-direction` | 帮助研究者快速进入一个陌生方向并建立领域认知地图 | 核心问题、概念与流程、方法脉络、实验惯例、研究入口及带注释参考论文 |
| `read-paper` | 帮助研究者快速理解一篇论文，并支持连续问答 | 引言、方法流程、关键模块与公式、1–2 个核心实验 |
| `write-paper-notes` | 将论文、阅读总结和讨论结果整理成可长期维护的笔记 | 融合个人理解的 Markdown 论文笔记 |
| `mine-research-ideas` | 与用户共同发现论文级研究故事，再发展连贯的方法路线 | 故事性 Idea、方法性 Idea、最小实验与 Research Proposal |
| `align-research-skill-requirements` | 为 AutoSkills 的科研工作流对齐和维护用户需求 | 分层、确认过且可增量更新的需求契约 |

四个科研 Skill 可以串联但不会互相取代；`align-research-skill-requirements` 是它们共享的前置需求层：

```text
             align-research-skill-requirements
                           │
             ┌─────────────┼─────────────────────┐
             ▼             ▼                     ▼
研究方向 ──► survey-research-direction ──► 领域认知与阅读路线
                                              │
论文 ───────────────► read-paper ────────────► 单篇理解与问答
                                              │
                                              ├──► write-paper-notes ──► 持久笔记
                                              │
                                              └──► mine-research-ideas ──► 故事与方法讨论
```

## 设计原则

- **阅读与笔记解耦**：阅读阶段负责解释和问答；笔记阶段负责压缩、组织和融合已有理解。
- **故事与方法解耦**：Idea Skill 先与用户确认值得研究的大问题，用户确认后才设计方法。
- **用户参与决策**：关键阶段必须停下来让用户选择、纠正或拒绝，Agent 不替用户完成整个研究判断。
- **领域自适应**：先了解当前领域重视指标、效率、可靠性、体验、能力还是科学理解，再评价故事质量。
- **避免组件堆砌**：方法中的组件必须围绕同一个中央机制形成必要链路。
- **对抗式创新检索**：主动寻找“这个 Idea 已经被做过”的最强证据，区分故事级碰撞和可替换的局部碰撞。
- **有依据地迁移方法**：可以借鉴已有工作的有效机制，但必须说明原机制的证据、新角色和实质差异。
- **需求与实现解耦**：需求档案用于约束当前运行，不会自动修改任何 Skill 的提示词或代码。
- **首次完整、后续增量**：首次调用建立目标 Skill 的需求档案，之后只确认当前任务带来的缺失、冲突或高影响变化。
- **分层管理**：用户级、Skill 级和任务级需求分别维护，临时要求不会自动升级为长期默认。
- **用户时间也是成本**：先利用现有上下文消除可推断项，只询问会显著改变质量、成本、风险或流程的问题。

## Idea Skill 工作流

`mine-research-ideas` 采用完整的人机协作流程：

1. **领域价值校准**：了解该领域和用户认为什么是重要贡献。
2. **研究空间对齐**：提取整体范式、关键矛盾、未验证前提和研究边界。
3. **故事性 Idea 发散**：提出若干论文级问题，不提前绑定模型结构。
4. **故事确认**：由用户选择并收敛研究主张、必要子问题和证伪条件。
5. **方法性 Idea 发散**：围绕确认的故事提出中央机制不同的端到端路线。
6. **文献与可行性收敛**：检索相近工作，检查创新边界、数据和算力条件。
7. **Proposal 整理**：形成标题、故事、方法、研究问题、最小实验和未决事项。

## 目录结构

```text
AutoSkills/
├── skills/
│   ├── survey-research-direction/
│   ├── read-paper/
│   ├── write-paper-notes/
│   ├── mine-research-ideas/
│   └── align-research-skill-requirements/
├── prompts/
│   └── chatgpt-deep-research-survey.md
├── evals/
│   ├── survey-research-direction/
│   ├── read-paper/
│   ├── write-paper-notes/
│   ├── mine-research-ideas/
│   └── align-research-skill-requirements/
└── sources/
    ├── read-paper/
    └── write-paper-notes/
```

每个 Skill 的 `SKILL.md` 定义触发范围和主流程；`references/` 保存按阶段加载的详细规则；`agents/openai.yaml` 提供界面元数据。`evals/` 包含 zero-shot 用例、期望输出和评分标准。`sources/` 记录设计参考及其实际采用范围，不参与运行时加载。

`prompts/` 保存面向非 Agent 产品功能的可复制提示词。例如 ChatGPT Deep Research 会自行提出研究计划、检索网页并生成带引用报告，因此使用任务说明书式提示词，而不是直接复用 Codex Agent 的 `SKILL.md`。

## 使用方式

将需要的目录放入支持 Agent Skills 的环境，或在 Codex 中直接指定 Skill 路径。安装后可以使用类似提示：

```text
Use $read-paper to help me understand this paper.

Use $survey-research-direction to help me quickly understand a new research direction and its main research questions.

Use $write-paper-notes to turn the paper, reading summary, and our Q&A into a durable note.

Use $mine-research-ideas to explore paper-level research stories with me. Do not design methods before I confirm a story.

Use $align-research-skill-requirements to establish my requirements for read-paper before it proceeds.
```

这些 Skill 可以单独使用。调用 `write-paper-notes` 时，如果提供 `read-paper` 的结果和后续问答，它会将澄清后的理解融合到笔记中，而不是输出 Q&A 记录。只有用户认可的研究 Idea 才会进入笔记。

## Evaluation

`evals/` 中的用例用于检查 Skill 的关键行为。例如：

- 是否完整阅读论文而不是只依赖摘要；
- 是否只选择最关键的一到两个实验；
- 笔记是否进行了概括而非复述对话；
- Idea Skill 是否在故事阶段主动与用户交互；
- 是否在用户确认故事前擅自设计方法；
- 借鉴已有机制时是否避免直接复刻。
- 首次调用是否只询问会实质影响结果的问题；
- 后续调用是否只进行增量确认；
- 任务级约束是否被错误升级为长期需求；
- 需求更新是否始终不会修改目标 Skill 的代码。

项目仍在迭代中。后续计划继续补充 Reviewer、实验执行和论文写作等相互独立的科研 Skills。
