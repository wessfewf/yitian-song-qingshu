# 《倚天：我宋青书，执掌武当》Skill 路由

本目录保存仅供 Chat 版通过 GitHub 仓库连接读取的项目级 Skill。Chat 版收到任务后，先读取项目根目录 `AGENTS.md`，再按任务类型选择最少的一组 Skill；不要一次性加载全部 Skill 和全部资料台账。

这些 Skill 不属于 Codex 本地审查环境，不安装到 Codex 本地技能目录，也不因 Codex 打开本仓库而自动触发。Chat 版负责依路由创作、规划或执行修改；Codex 仍按本地独立流程审查、归档和维护台账。

## 信息优先级

用户本次最新要求 ＞ 当前正文或章纲 ＞ `AGENTS.md` 登记的最新状态 ＞ 当前阶段基线与本次触发的专项台账 ＞ 旧规划和更早版本。

已归档事实、境界、系统规则、人物知情、伤势、物件状态，以及用户标记为“固定”“锁定”“不得修改”的内容属于硬边界，不能默认改动。

## 任务路由

| 任务 | 必读 Skill | 条件追加 |
| --- | --- | --- |
| 创作或续写单章正文 | `yitian-chapter-writing` | 有正式战斗时加 `yitian-combat-writing`；涉及原著关键节点或待核疑点时加 `yitian-canon-butterfly`；人物关系发生实质变化时加 `yitian-character-relationship` |
| 规划章节、阶段大纲或调整后续走向 | `yitian-plot-planning` | 涉及人物／感情线时加 `yitian-character-relationship`；涉及原著节点时加 `yitian-canon-butterfly`；规划大战时加 `yitian-combat-writing` |
| 按明确意见修改正文 | `yitian-revision-executor` | 按问题类型追加正文、人物、战斗或原著专项 Skill |
| 只审查、不修改 | 依项目 `AGENTS.md` 与 `16_审校规则.md` 执行 | 不因本目录存在而自动调用正文创作或修改 Skill |

## 人物口吻按需读取

宋青书或赵敏在正文中有直接台词时，`yitian-chapter-writing` 才读取对应口吻参考。只被提及、被转述或作为幕后行动者时不读。其他人物依据归档正文、人物台账、身份和现场关系处理，不建立全人物常驻口吻库。

## 职责分界

- Skill 负责稳定工作方法，不复制会频繁变化的章节事实和人物数值。
- 实时状态仍以 `AGENTS.md`、当前阶段基线和专项台账为准。
- Chat 版产出待审正文或规划；Codex 的审查、归档和台账更新仍按项目原流程执行。
- 未经用户明确要求，不提交、不推送、不修改正式归档正文、manifest 或资料台账。
