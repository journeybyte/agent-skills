# 技能文档架构

## 设计目标

技能文档同时服务两类读者：智能助手激活时只加载少量内容即可判断是否适用，需要细节时再按引用取用；维护者修改一处约束，不应在多个文件里重复同步。

## 分层结构

| 层 | 位置 | 职责 | 加载时机 |
|---|---|---|---|
| 触发层 | frontmatter `description` | 描述用途与触发场景，决定技能是否被激活 | 常驻 |
| 概览层 | `SKILL.md` 的 Description / Instructions | 范围边界、权限、执行步骤概要、文档处理原则、异常处理与反馈引用 | 激活时 |
| 详规层 | `SKILL.md` 的 Prompt Template | 完整流程（Step 0–6）、判定规则、文档骨架 | 激活时 |
| 引用层 | `references/*.md` | 行为准则原文、示例、反馈格式、产物规则、档位、速查 | 按需读取 |

`work-daily-report` 规则量小，未拆分引用层，全部内容收敛在单个 `SKILL.md` 内。`openidea-plugin-release` 将官方文档对比与细则下沉到 `references/`，并附 `scripts/` 与 `assets/`。

## 引用规则

- 引用统一写成 `references/<文件名>.md`，脚本会检查文件是否真实存在
- 同一约束只在定义它的文件里写一遍，其他位置只写引用与用途
- `references/` 内文件可以相互引用同级文件名，但不得复制对方的规则正文
- 新增引用文件必须同步登记到 `README.md`，否则自检失败

## 一致性约束

| 约束 | 落点 | 校验方式 |
|---|---|---|
| `name` 与目录名一致 | 各 `SKILL.md` frontmatter | 自检项 1 |
| 引用文件存在 | `SKILL.md` 与 `references/` | 自检项 2 |
| 代码围栏成对 | 全部 Markdown | 自检项 3 |
| 表格列数一致 | 全部 Markdown | 自检项 4 |
| 状态前缀齐全 | `references/feedback.md` | 自检项 5 |
| 交付摘要项数 | `references/examples.md` | 自检项 6 |
| README 登记完整 | `README.md` | 自检项 7 |
| 行为准则独立且被引用 | `references/behavior.md` | 自检项 8 |

校验逻辑与失败处理见 [VALIDATION.md](VALIDATION.md)。

## 行为准则的特殊地位

`references/behavior.md` 是唯一固定原文：生成到任意项目的 `AGENTS.md` 时必须逐字复制，不改写、不翻译、不调整章节顺序。修改该文件会影响所有项目的 `AGENTS.md` 内容，属于跨仓库变更。

## 命名约定

| 对象 | 约定 | 示例 |
|---|---|---|
| 技能目录 | `kebab-case`，与 frontmatter `name` 一致 | `project-docs` |
| 技能定义文件 | 固定为 `SKILL.md` | `skills/project-docs/SKILL.md` |
| 引用文件 | `kebab-case.md` | `references/quickref.md` |
| 技能产出的项目文档 | 白名单内 `UPPER_SNAKE_CASE.md` | `docs/API_CONVENTIONS.md` |
| 根目录特殊文件 | 全大写 | `README.md`、`AGENTS.md`、`CHANGELOG.md` |

## 扩展落点

- 新增技能：只加目录与 `SKILL.md`，复用现有 `references/` 结构，不改脚本
- 新增约束：先在 `SKILL.md` 或对应 `references/` 文件定义，再决定是否补自检项，避免规则与校验分叉
- 新增技能产物：从 `references/profiles.md` 的档位清单与 `products.md` 的内容规则进入，不直接改 Prompt Template 正文
