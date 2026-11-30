# agent-skills

AI Agent 技能集合仓库：技能以 Markdown 描述，文档一致性由 Node.js 脚本校验。

## 行为准则

冲突时的优先级：正确性（含可验证）> 最小改动 > 简洁。为验证正确性写的测试、为定位而扫的目录，不算超出范围。

### 1. Think Before Coding

**先核实前提，再动手。**

- 开发前先看场景导航，只读与任务相关的文档
- 命令、路径、版本一律取自项目配置文件；找不到就问，不猜
- 前提有误或信息缺失时先指出并说明依据，不按错误前提硬做
- 区分事实、推断与主观偏好；数字和结论说明来源，无法核实的标为推断
- 卡住就停下说清卡点；有多种理解时列出可能，不默认其中一种

### 2. Simplicity First

**先做最小实现，按需扩展。**

- 只实现本次需求，不提前加"以后可能用"的配置与抽象
- 单处逻辑不抽公共方法；相同逻辑出现第 2 次时再抽取并说明取舍
- 新增依赖前先说明现有依赖为什么做不到；不为不会发生的场景写兜底

### 3. Surgical Changes

**只改与任务直接相关的代码。**

- 改某个目录前，先看同目录已有文件的写法，沿用现有风格
- 只做任务内的改动，不重构没坏的部分、不做"顺手优化"
- 发现无关死代码或问题，指出来但不动；自检 diff 每行都能对应到任务

### 4. Goal-Driven Execution

**先定义"做对了"的标准，再实现并验证。**

- 加功能 → 先写清验收条件，再实现
- 修 bug → 先写能复现的失败用例，定位根因后修复，改完必须转绿；无法自动化时写出可复现的手动步骤；不只处理表面症状
- 重构 → 先确认行为不变，用测试或 diff 验证
- 多步任务列计划：1. [步骤] → verify: [检查]

## 技术栈概览

| 层面 | 事实 |
|---|---|
| 内容载体 | Markdown + YAML frontmatter（`skills/*/SKILL.md`） |
| 运行时 | Node.js ESM（`scripts/check-skills.mjs`），无第三方依赖 |
| 构建与依赖 | 根目录无 `package.json`，无构建、打包、安装步骤 |
| 分发 | skills.sh CLI（`npx skills add journeybyte/agent-skills`） |
| 许可 | MIT |

## 场景导航

| 场景 | 文档 |
|---|---|
| 项目定位、目录结构、技术栈、维护流程 | [docs/PROJECT.md](docs/PROJECT.md) |
| 技能文档分层、引用规则与一致性约束 | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) |
| 自检脚本校验项、失败定位与 fixtures 对照 | [docs/VALIDATION.md](docs/VALIDATION.md) |

## 常用命令

| 目的 | 命令 | 来源 |
|---|---|---|
| 校验文档结构与引用一致性 | `node scripts/check-skills.mjs` | `scripts/check-skills.mjs` |
| 安装全部技能 | `npx skills add journeybyte/agent-skills` | `README.md` |
| 安装单个技能 | `npx skills add journeybyte/agent-skills@project-docs` | `README.md` |
| 检查并更新已安装技能 | `npx skills check` / `npx skills update` | `README.md` |

仓库本身不提供 dev / build / lint 脚本，修改后以自检脚本作为唯一验证入口。

## 测试方式

- 无单元测试框架；`node scripts/check-skills.mjs` 是唯一自动化校验，覆盖 frontmatter、references 引用、代码围栏、表格列数、状态前缀、交付摘要项数、README 登记、行为准则引用
- 典型案例的期望产出见 [fixtures/EXPECTED.md](fixtures/EXPECTED.md)，修改技能后按清单对照实际产出
- 自检通过时会输出校验文件数，失败时逐条列出文件与原因

## 注意事项

- 同一约束只在一处定义，其他位置引用，不在多处复制规则
- 行为准则原文固定在 `skills/project-docs/references/behavior.md`，逐字嵌入各项目 AGENTS.md，不随本项目改动
- 新增技能：目录名用 `kebab-case`，`SKILL.md` 的 frontmatter `name` 必须与目录名一致，并在 README 中登记
- `references/` 下的文件改动后，README 的登记与自检脚本的校验项需保持同步，否则自检失败
- `fixtures/` 是技能产出样例，不是可运行工程；改动 fixture 结构与 `EXPECTED.md` 期望清单需同时调整
- 本仓库的 `AGENTS.md` 与 `docs/` 由 `project-docs` 技能生成，手工修改后应重新运行自检
