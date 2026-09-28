# 《倚天》写作 Skill 路由

本目录服务用户明确绑定的《倚天：我宋青书，执掌武当》项目。

先读 [项目入口](../../AGENTS.md) 和 [当前创作快照](../../当前创作快照.md)，再按本轮任务选择一个主流程。完整职责分工见 [创作工作流](../../创作工作流.md)。

当前默认分工是：

- **Codex**：正文主创，根据最新仓库状态、上一章、下一章施工卡和必要 Skill／人物卡直接成稿，并由用户在 Codex 侧继续修改；用户明确交代仓库施工任务时，也按既定规格实际新建／修改 Skill 文件、README／索引、检查路径、运行验证和检查 diff；
- **ChatGPT**：剧情讨论、正式归档、连续性数据库维护、当前快照和下一章施工卡；同时负责 Skill 的方法设计、职责边界、结构和施工规格；
- **Work**：阶段总审与大范围研究；
- **GPT-6 Pro**：关键阶段的独立二审／红队，不接管日常规划；重点做长链因果、可读性、人物漂移、对手反推、关键施工卡预演和下一阶段上位矛盾审查。Pro结论默认只作建议，须用户确认后才由ChatGPT同步。

Skill 开发按上述分工衔接，不让 ChatGPT 与 Codex 各自重新设计同一个 Skill。

Skill只负责“怎么做”，不保存实时剧情状态。**施工卡正文不写入仓库；仓库只保存下一章硬接口、阶段规划和正式状态。**

| 本次请求 | 主流程 | 可按问题追加的方法 |
| --- | --- | --- |
| 新写一章、按施工卡成稿、续写或补写正文、整体重新创作 | [chapter-writing](yitian-chapter-writing/SKILL.md) | 完整创作默认配合 [jinyong-style](yitian-jinyong-style/SKILL.md) 的传统武侠文风；用户本轮另给临时文风 Skill 时按用户最新指定执行。片段续写只处理片段；按有效卡成稿不重新启动全套规划 |
| 局部修订、执行用户修改意见、基于现稿整章精修或去AI味 | [revision-executor](yitian-revision-executor/SKILL.md) | 按明确问题补专项，不扩大授权；涉及事件重构、紧迫感或期待感才追加crisis-expectation，不把只改台词扩成大纲重写 |
| 章纲、下一章构思、施工卡、连续章节、阶段规划、改线或后续讨论 | [plot-planning](yitian-plot-planning/SKILL.md) | **默认先结合 [crisis-expectation](yitian-crisis-expectation/SKILL.md) 设计大事件、画外推进、危机接力与回报，再结合 [serial-pacing](yitian-serial-pacing/SKILL.md) 检查章节分配。** 不等用户再次提醒。单个事实查询不伪装成规划；关系、复杂战斗与具体原著疑点按需处理 |
| 单独起、改章节名 | [revision-executor](yitian-revision-executor/SKILL.md) | 只处理题名，读取 [章节命名](yitian-chapter-writing/references/chapter-titles.md)；不重写正文、不自动改已归档文件 |
| 只评价、审查或复核 | [审校规则](../../16_审校规则.md) | 对事件平、拖、没有压迫感／期待感、路遇小事串联的诊断，必须读取 [crisis-expectation](yitian-crisis-expectation/SKILL.md) 及其审查页，必要时结合serial-pacing；其他专项按问题读。保持只读，不生成替换稿，除非用户明确要求 |

规划或施工卡需要题名时，直接引用 [章节命名](yitian-chapter-writing/references/chapter-titles.md) 给暂名；成稿端复核。只评价标题沿用上表只读入口，不启动修订；本附页不构成第二个主流程。

## 危机与期待的默认接入（2026-09-28）

自然语言请求“下一章怎么安排”“之后怎么写”“下一部分自己规划”“给我施工卡”“这段赶路太平”“要更有紧迫感／期待感”，均按上表自动加载，不要求点名技能。

读取顺序是本轮事实与目标 → plot-planning主流程 → crisis-expectation主文件和宋青书适配页 → 形成候选因果与章分配 → serial-pacing一次复核 → 回到同一份规划。案例库按当前难点选读，不每章重读五十例。已经有效读取且未变的材料可以复用。

本次接入只增加方法，不改已归档正文、实时状态、未来具体胜负或现有授权。人物未知信息与作者拟定方案严格区分，不以“尚未揭示”阻止正常构思，也不把候选内容倒灌成已发生事实。

## 新章正文的默认读取包

普通章节不要重新通读全书。Codex默认读取：

1. `AGENTS.md`；
2. `当前创作快照.md`；
3. 上一章最终有效正文（至少读足够承接的结尾；同场无缝承接则读完整上一章）；
4. 用户／ChatGPT在当前聊天中给出的最新施工卡；没有施工卡且用户明确允许直写时，才依赖快照硬接口；
5. 本目录选择一个主 Skill；
6. 本章真正相关的人物卡／专项 Skill。

出现具体疑点才补读专项台账、旧章、原著或历史资料。

普通章默认直接写，不要求先生成一份完整大纲给用户确认；阶段开篇／收束、重大人物登场、大战、突破、死亡、重大感情节点、重大传承、多伏笔集中回收等关键章，可使用 ChatGPT 另做的详细施工指令。

按已确认施工卡写正文时，chapter-writing 不再额外默认加载 serial-pacing 或 crisis-expectation重做剧情。若用户明确让正文端自行决定下一部分、补全缺失框架，或授权结构重写，实际构思环节仍须调用crisis-expectation；其结论并入同一任务，不另开第二套大纲。

## 专项何时值得读取

- [crisis-expectation](yitian-crisis-expectation/SKILL.md)：上述规划任务的默认事件结构专项。负责牵挂对象、事件独立推进、真实时限、路途与目的地联系、危机重叠／接力、主动反击和期待兑现。首先读 [宋青书适配](yitian-crisis-expectation/references/project-profile.md)，需要结构参照时读 [原著五十例](yitian-crisis-expectation/references/canon-cases.md)，审查读 [审查与交付](yitian-crisis-expectation/references/audit-and-handoff.md)。不决定当前事实、不授权改稿、不要求每章制造灾难。
- [serial-pacing](yitian-serial-pacing/SKILL.md)：由 plot-planning 在上述规划任务中默认配合调用，复核连续章节功能去重、可删除测试、压力形态变化、读者回报分配、信息／人物兑现、章尾现实条件和战争线节奏；不另造主悬事，不接管crisis-expectation的事件结构设计。只讨论单个剧情事实、人物动机或局部可能性且不涉及章节分配时，不必加载。
- [dialogue-writing](yitian-dialogue-writing/SKILL.md)：用户要求对白专项，或重要交流的信息组织、关系互动、谈判试探确需细化；普通短答、礼貌问话和出现多人不单独触发。
- [character-portrayal](yitian-character-portrayal/SKILL.md)：新写关键决策、重要对白或高压反应需要明确人物差异，或修改／评价确有口吻与人格问题。仅按索引读取相关人物卡；错字、标点及不改变人物表现的小修不触发。
- [character-relationship](yitian-character-relationship/SKILL.md)：关系发生实质转变或用户专项检查推进边界。稳定关系的日常互动不自动触发。
- [combat-writing](yitian-combat-writing/SKILL.md)：需要细化正式交锋、群战、追逃、阵法空间或胜负条件。简单动作由主流程检查成立条件。
- [canon-butterfly](yitian-canon-butterfly/SKILL.md)：关键原著节点存在待核成立条件、文本与已知记录冲突、用户明确核对或标记待核。既有核对结论仍有效时复用；不因每次规划都重新考据。
- [jinyong-style](yitian-jinyong-style/SKILL.md)：完整创作的默认文风层，或明确文风调整／评价。不接管事实、人物状态和胜负。

## 人物卡与实时状态边界

人物卡主要保存稳定人格、价值排序、说话习惯、决策机制和长期身份。

地点、当前任务、即时关系、知情、伤势、境界、武功熟练度、重要物件等实时变化，优先读取 `当前创作快照.md` 和相关实时台账，不把每章变化反复写进稳定人物卡。

如果用户本轮提供未正式入GitHub的临时人物卡／文风 Skill，可在本轮优先使用；执行端必须明确它是临时材料，不得假称仓库正式版本已经更新。

## 归档不是Skill任务

Codex生成正文或用户在Codex侧修改正文，不自动触发GitHub正式归档。

用户将最终正文交给ChatGPT并明确要求“归档第XXX章”或等价操作后，才按根目录 `AGENTS.md` 和 `创作工作流.md` 执行正式归档与状态更新。

一个主流程完成任务，各专项只解决自己的问题；已完成的检查交回主流程，不再接力全章重写。共用的保真、修改和交付规则见 [写作约定](写作约定.md)，按本轮范围使用。

任何执行端是否能读取、写入仓库或运行本地检查，取决于当前实际连接能力。只有在有实际读取／写入／执行结果时，才声称已经完成。
