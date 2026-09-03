# 《倚天：我宋青书，执掌武当》Skill 路由

本目录保存仅供 Chat 版通过 GitHub 仓库连接读取的项目级 Skill。Chat 版收到任务后，先读取项目根目录 `AGENTS.md`，再按任务类型选择最少的一组 Skill；不要一次性加载全部 Skill 和全部资料台账。

这些 Skill 不属于 Codex 本地审查环境，不安装到 Codex 本地技能目录，也不因 Codex 打开本仓库而自动触发。Chat 版负责依路由创作、规划或执行修改；Codex 仍按本地独立流程审查、归档和维护台账。

## 信息优先级

用户本次最新要求 ＞ 当前正文或章纲 ＞ `AGENTS.md` 登记的最新状态 ＞ 当前阶段基线与本次触发的专项台账 ＞ 旧规划和更早版本。

已归档事实、境界、系统规则、人物知情、伤势、物件状态，以及用户标记为“固定”“锁定”“不得修改”的内容属于硬边界，不能默认改动。

## 任务路由

| 任务 | 必读 Skill | 条件追加 |
| --- | --- | --- |
| 创作、续写或整体重写单章正文 | `yitian-chapter-writing` + `yitian-jinyong-style` | 重要对白、谈判、谋划、多人议事、智斗、审问、试探或情报汇报承担明显剧情功能时，加 `yitian-dialogue-writing`；需要实质塑造人物时加 `yitian-character-portrayal`；正式战斗承担重要剧情功能时加 `yitian-combat-writing`；人物关系发生实质变化时加 `yitian-character-relationship`；命中原著关键节点或待核疑点时加 `yitian-canon-butterfly` |
| 规划后续、逐章章纲、阶段大纲或调整走向 | `yitian-plot-planning` | 明确规划人物个性化对白、关键决策、人格化反应或高压表现时加 `yitian-character-portrayal`，普通章纲不触发；关系线发生实质转变时加 `yitian-character-relationship`；进入原著关键节点或出现明确疑点时加 `yitian-canon-butterfly`；需要细化正式大战的胜负、调度或空间过程时加 `yitian-combat-writing`；不加载 `yitian-dialogue-writing` |
| 按明确意见修改正文局部问题 | `yitian-revision-executor` | 用户明确要求统一或调整《倚天》原著叙事质感时，加 `yitian-jinyong-style`；用户指出机械对白、字段问答、汇报感、会议纪要感、明知故问或配角只给主角递话时，加 `yitian-dialogue-writing`；涉及实际修改人物对白、语言、神态、动作、判断、处事、战斗人格、高压反应或明确的人设失真时，加 `yitian-character-portrayal`；不默认追加 `yitian-chapter-writing`；仅在正式战斗结构、关系实质变化或原著疑点确实需要专项处理时，分别追加对应专项 Skill |
| 只审查、不修改 | 依项目 `AGENTS.md` 与 `16_审校规则.md` 执行 | 普通审章不自动加载人物表现 Skill；明确审查人物是否写崩、对白是否符合人物、人物是否同声同气，或神态、动作、处事是否符合人物时，可加 `yitian-character-portrayal`；不因本目录存在而自动调用正文创作或修改 Skill |

## 对白专项按需路由

- 完整正文只有在重要对白或相关场景承担明显剧情功能、需要专项处理时，才追加 `yitian-dialogue-writing`。章节中仅仅有人说话、出现普通寒暄、简短口令或少量功能性短答，不触发该 Skill。
- 规划任务只确定对话目标、人物立场、冲突、必要信息和结果，不提前施工完整对白，因此不加载 `yitian-dialogue-writing`。
- 用户明确要求修改机械对白等局部问题时，以 `yitian-revision-executor` 为主 Skill，条件追加 `yitian-dialogue-writing`。最终即使输出整章干净版，也不得据此改成 `yitian-chapter-writing` 主导。
- `yitian-dialogue-writing` 负责一场对话的信息流、目的和结构；`yitian-character-portrayal` 负责具体人物怎样说、怎样判断、怎样反应，并通过其 `references/INDEX.md` 定向读取实际需要的人物卡；`yitian-character-relationship` 仍只负责当前关系阶段和变化边界。各专项按需组合，不因加载一个便自动加载全部人物卡或其他专项。

## 文风专项路由

- 完整正文固定加载 `yitian-chapter-writing` 与 `yitian-jinyong-style`。前者负责事实、因果、知情、战力通用边界、篇幅和交付；后者负责叙事距离、句段呼吸、场景转接、心理落地、武学说明方式、情绪克制与章末余韵。
- 规划任务不加载 `yitian-jinyong-style`。规划只确定事件、人物动机、必要信息、结果和后续接口，不提前施工正文文风。
- 局部修改仍以 `yitian-revision-executor` 为主；只有用户明确要求调整本书原著式叙事质感或修复该文风层问题时才追加 `yitian-jinyong-style`，不因最终交付干净整章而切换正文主路由。
- 文风 Skill 不接管重要对白结构、人物口吻、关系阶段、战力胜负或原著事实核对，也不因自身加载而自动触发这些专项。

主 Skill 由用户要求的交付物决定，不能因为内容中“出现人物、打斗或原著角色”就自动叠加专项 Skill。专项 Skill 只有在其专门判断会实际改变方案或正文时才加载；通用因果、战力、人物反应和信息边界检查由当前主 Skill 自行完成。

用户指出局部问题并要求修改时，`yitian-revision-executor` 始终是主 Skill。需要沿用正文 Skill 的通用因果或战力标准时，只定向参考其“本项目正文落地硬标准”的相关条目，不切换主路由；只有用户要求脱离现稿整体重写一章时，才以 `yitian-chapter-writing` 为主。

局部修改涉及某人物的直接对白、语言风格、神态、动作、判断方式、处事方式、正式战斗中的人格选择、高压反应，或明确的“人物不像本人／人物写崩／人物同声同气”等问题时，以 `yitian-revision-executor` 为主并追加 `yitian-character-portrayal`。只按 `references/INDEX.md` 读取本次实际需要修改的人物卡；人物只被提及或修改内容与人物表现无关时不触发，也不得因此读取全部人物卡或自动加载完整 `yitian-chapter-writing`。

普通因果、战力、错字和综合审章不自动加载 `yitian-character-portrayal`。用户明确要求专项检查某人物是否写崩、对白是否符合人物、多个人物是否同声同气，或神态、动作、判断、处事是否符合人物时，才追加该 Skill，并只读取被检查人物卡。若相关卡仍标记为 `pending-evidence`，必须明确原著证据尚未建立，不得凭常识、影视印象、百科或模糊记忆完成原著人格审查。

## 人物表现按需读取

正文需要重要直接对白、关键决策、人格化动作或神态、正式战斗中的性格选择、谈判冲突或高压反应时，追加 `yitian-character-portrayal`。先确定实质表现人物集合，再由其 `references/INDEX.md` 定向读取对应人物卡；未触发人物不得读取，创作中临时增加重要表现时必须先补读再写。人物只被提及、转述命令、背景站场或只有不承担辨识功能的普通短答时不触发。

`yitian-character-portrayal` 负责“怎么说、怎么动、怎么判断、怎么表现”；`yitian-character-relationship` 负责“当前关系是什么、允许推进到哪里”。二者可以在关系实质变化的正文中组合，但不得互相复制人物实时关系或稳定表现资料。

## 完整正文默认篇幅

- 用户要求从头创作、续写、补写或整体重写一章完整正文时，必须走 `yitian-chapter-writing` 的固定字数流程。依据明确意见做局部修订时仍走 `yitian-revision-executor`，即使交付形式是干净整章。
- 用户本次没有另定篇幅时，以约 2500 字为目标，2400—2700 字均属正常交付区间；该字数包含正文标点符号。
- 用户本次明确给出字数、区间或上限时，以本次要求覆盖默认值。
- 完整正文交付后必须附字数统计；短片段、章纲、讨论、审查意见和局部台词修改不触发这一要求。

## 职责分界

- Skill 负责稳定工作方法，不复制会频繁变化的章节事实和人物数值。
- 实时状态仍以 `AGENTS.md`、当前阶段基线和专项台账为准。
- Chat 版产出待审正文或规划；Codex 的审查、归档和台账更新仍按项目原流程执行。
- 未经用户明确要求，不提交、不推送、不修改正式归档正文、manifest 或资料台账。
