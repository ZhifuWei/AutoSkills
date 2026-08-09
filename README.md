# AutoSkills

AutoSkills 是一组面向 AI 科研工作流的可复用 Agent Skills。目前聚焦需求对齐、方向调研、论文阅读、个性化笔记、研究 Idea 挖掘和投稿论文写作，并将不同任务解耦。

## Skills

| Skill | 目标 | 主要输出 |
|---|---|---|
| `survey-research-direction` | 帮助研究者快速进入一个陌生方向并建立领域认知地图 | 核心问题、概念与流程、方法脉络、实验惯例、研究入口及带注释参考论文 |
| `read-paper` | 帮助研究者快速理解一篇论文，并支持连续问答 | 引言、方法流程、关键模块与公式、1–2 个核心实验 |
| `write-paper-notes` | 将论文、阅读总结和讨论结果整理成可长期维护的笔记 | 融合个人理解的 Markdown 论文笔记 |
| `mine-research-ideas` | 与用户共同发现论文级研究故事，再发展连贯的方法路线 | 故事性 Idea、方法性 Idea、最小实验与 Research Proposal |
| `write-research-paper` | 将已确认的研究故事、方法和真实实验组织为目标顶会论文 | 中文 Markdown 草稿、英文 LaTeX、Narrative/Venue Contract 与 Claim-Evidence Map |
| `align-research-skill-requirements` | 为 AutoSkills 的科研工作流对齐和维护用户需求 | 分层、确认过且可增量更新的需求契约 |

五个科研 Skill 可以串联但不会互相取代；`align-research-skill-requirements` 是它们共享的前置需求层：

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
                                              └──► mine-research-ideas ──► 故事与方法讨论
                                                                            │
研究材料、方法与实验 ────────────────────────────────────────────────────────┴──► write-research-paper
                                                                                  ├──► 中文 Markdown 草稿
                                                                                  └──► 英文 LaTeX 投稿稿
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
- **写作记忆分层**：个人偏好、论文模块知识和会议规则/taste 分开维护，只在当前写作任务中合并。
- **故事与证据先行**：方法已有但故事不清楚时，先确认 Narrative Contract；论文中的每个核心主张都要对应真实证据。

## Idea Skill 工作流

`mine-research-ideas` 采用完整的人机协作流程：

1. **领域价值校准**：了解该领域和用户认为什么是重要贡献。
2. **研究空间对齐**：提取整体范式、关键矛盾、未验证前提和研究边界。
3. **故事性 Idea 发散**：提出若干论文级问题，不提前绑定模型结构。
4. **故事确认**：由用户选择并收敛研究主张、必要子问题和证伪条件。
5. **方法性 Idea 发散**：围绕确认的故事提出中央机制不同的端到端路线。
6. **文献与可行性收敛**：检索相近工作，检查创新边界、数据和算力条件。
7. **Proposal 整理**：形成标题、故事、方法、研究问题、最小实验和未决事项。

## Paper Writing Skill 工作流

`write-research-paper` 支持从零组织、续写半成品和修改现有论文：

1. **需求与材料审计**：确认写作场景、目标 venue、语言流程、文件边界和真实证据。
2. **故事提炼**：从已有方法与实验生成候选故事，由用户确认 Narrative Contract。
3. **会议校准**：核验当年官方要求，并从 Best/Outstanding、Oral/Spotlight、高引用和同类型论文中提炼 venue taste。
4. **架构设计**：形成 section、页数、图表计划和 Claim-Evidence Map。
5. **中文写作**：默认使用 Markdown 逐模块讨论和修改。
6. **英文转写**：在保持公式、引用、数字与术语一致的前提下写入目标 LaTeX。
7. **全文校验**：检查故事一致性、证据边界、个人偏好、模块质量和会议合规。

写作时同时加载但不混合三类记忆：本地个人偏好、跨会议模块知识、按年份和 Track 维护的会议规则与 taste。

## 目录结构

```text
AutoSkills/
├── skills/
│   ├── survey-research-direction/
│   ├── read-paper/
│   ├── write-paper-notes/
│   ├── mine-research-ideas/
│   ├── write-research-paper/
│   └── align-research-skill-requirements/
├── prompts/
│   └── chatgpt-deep-research-survey.md
├── evals/
│   ├── survey-research-direction/
│   ├── read-paper/
│   ├── write-paper-notes/
│   ├── mine-research-ideas/
│   ├── write-research-paper/
│   └── align-research-skill-requirements/
└── sources/
    ├── read-paper/
    ├── write-paper-notes/
    └── paper-writing/
```

每个 Skill 的 `SKILL.md` 定义触发范围和主流程；`references/` 保存按阶段加载的详细规则；`agents/openai.yaml` 提供界面元数据。`evals/` 包含 zero-shot 用例、期望输出和评分标准。`sources/` 记录设计参考及其实际采用范围，不参与运行时加载。

`prompts/` 保存面向非 Agent 产品功能的可复制提示词。例如 ChatGPT Deep Research 会自行提出研究计划、检索网页并生成带引用报告，因此使用任务说明书式提示词，而不是直接复用 Codex Agent 的 `SKILL.md`。

## 安装

AutoSkills 按完整套件部署，安装时一次性加入全部 Skills；运行具体任务时，再调用对应的 Skill。Codex 用户可以执行：

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo ZhifuWei/AutoSkills \
  --path skills/align-research-skill-requirements \
         skills/survey-research-direction \
         skills/read-paper \
         skills/write-paper-notes \
         skills/mine-research-ideas \
         skills/write-research-paper
```

安装完成后，请新开一个 Codex 任务，让 Skills 被重新发现。

## 首次使用

首次调用任一科研 Skill 时，应明确要求它先对齐需求、展示需求契约，并等待确认；确认前不执行正式任务。例如：

```text
第一次使用 $read-paper。请先和我对齐论文阅读需求，给出简短的需求契约，等我确认后再阅读这篇论文：<PDF 或 URL>

第一次使用 $survey-research-direction。请先和我对齐综述目标、范围和输出偏好，等我确认后再调研：<研究方向>

第一次使用 $write-paper-notes。请先和我对齐笔记结构和压缩程度，等我确认后再整理：<论文、阅读总结与问答>

第一次使用 $mine-research-ideas。请先和我对齐 Idea 的方向、贡献标准与资源边界，等我确认后再开始讨论：<论文或方向>

第一次使用 $write-research-paper。请先和我对齐写作场景、目标会议、语言流程和文件边界，等我确认后再根据这些方法与实验提炼论文故事：<研究项目>
```

确认后的长期偏好统一保存在工作区的 `.autoskills/requirements.json`。这是唯一的需求数据库；不会为每个 Skill 额外生成中间 JSON，也不会自动修改 Skill 代码。

后续调用会读取已有需求，只对当前任务中缺失、冲突或影响较大的变化进行增量确认：

```text
Use $read-paper to help me understand this paper: <PDF or URL>.

Use $survey-research-direction to survey <research direction>.

Use $write-paper-notes to turn the paper, reading summary, and our Q&A into a durable note.

Use $mine-research-ideas to explore paper-level research stories with me. Do not design methods before I confirm a story.

Use $write-research-paper to refine the story and draft this paper for <venue/year/track>.
```

调用 `write-paper-notes` 时，如果提供 `read-paper` 的结果和后续问答，它会将澄清后的理解融合到笔记中，而不是输出 Q&A 记录。只有用户认可的研究 Idea 才会进入笔记。

## Evaluation

涉及真实论文的本地用例不绑定开发者机器路径。运行前请设置一个当前环境可访问的 PDF：

```bash
export AUTOSKILLS_TEST_PAPER="/absolute/path/to/a-test-paper.pdf"
```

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
- Paper Writing Skill 是否在故事、会议与架构确认前避免直接生成整篇论文；
- 是否把个人、模块与会议记忆保持分离；
- 是否拒绝超出真实实验和引用证据的论文主张。

项目仍在迭代中。后续计划继续补充 Reviewer、实验执行等相互独立的科研 Skills。
