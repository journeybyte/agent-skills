# 项目概览

## 定位

`agent-skills` 是 AI Agent 技能集合：每个技能由一个目录描述，通过 skills.sh CLI 分发，供 Trae 等智能助手在对话中激活。仓库没有运行时代码与构建产物，核心工作是维护技能文档及其引用一致性。

## 技术栈

| 项 | 说明 |
|---|---|
| 内容格式 | Markdown + YAML frontmatter（`name` / `description`） |
| 脚本运行时 | Node.js ESM（`.mjs`），使用 `node:fs` / `node:path` / `node:url`，无第三方依赖 |
| 依赖管理 | 根目录无 `package.json`、无 lockfile；不需要安装依赖即可运行自检 |
| 分发 | skills.sh CLI（`npx skills add journeybyte/agent-skills`） |
| 许可 | MIT |

## 目录结构

| 路径 | 作用 |
|---|---|
| `AGENTS.md` | 主索引：行为准则、场景导航、常用命令与测试方式 |
| `docs/` | 由 `project-docs` 生成的场景化子文档 |
| `skills/project-docs/SKILL.md` | 项目文档技能：模式判定、文档档位、Prompt Template 全流程 |
| `skills/project-docs/references/` | 行为准则原文与按需加载的细则文档（见下表） |
| `skills/work-daily-report/SKILL.md` | 工作日报技能：按日期区间从 git 提交生成本人日报，单文件定义 |
| `skills/openidea-plugin-release/SKILL.md` | OpenIDEA 插件发布技能：开发、调试、签名打包、Release 与市场上架 |
| `skills/openidea-plugin-release/references/` | 官方文档对比与细则：主题、Manifest、版本兼容、打包、市场、排错 |
| `skills/openidea-plugin-release/scripts/` | 文档抓取、密钥生成、签名打包、Release 辅助脚本 |
| `skills/openidea-plugin-release/assets/` | publisher、plugin registry 条目与 PR 描述模板 |
| `scripts/check-skills.mjs` | 仓库自检脚本：校验 frontmatter、引用、表格、反馈格式等 |
| `fixtures/EXPECTED.md` | 典型案例的期望产出清单 |
| `fixtures/l1-monorepo/` | L1 + monorepo 示例仓库（pnpm workspace 两包，各含包内组件文档） |
| `fixtures/l1-vue-app/` | L1 精简档示例仓库（Vue 应用，含组件目录与请求封装） |
| `fixtures/l3-lib/` | L3 对外示例仓库（带 exports/types、SECURITY、发布流水线） |
| `README.md` | 项目说明、安装方式、技能规范与本地开发流程 |
| `CHANGELOG.md` | 技能变更记录，按 Keep a Changelog 结构 |
| `LICENSE` | MIT 许可证 |
| `.codebuddy/` | 本地工具目录 |

`skills/project-docs/references/` 文件职责：

| 文件 | 职责 |
|---|---|
| `behavior.md` | 行为准则原文，逐字嵌入各项目 `AGENTS.md` |
| `examples.md` | 各模式输出结构与交付摘要示例 |
| `feedback.md` | 问题清单、交付摘要项数、状态前缀定义 |
| `products.md` | README、API 参考等扩展产物的内容规则 |
| `profiles.md` | 仓库画像、L1/L2/L3 档位与产物清单 |
| `quickref.md` | 触发说法、错误用法与高频问题速查 |

## 架构模式

技能文档分四层：frontmatter `description` 负责触发，`SKILL.md` 的 Description / Instructions 承载概览，Prompt Template 承载完整流程，细则下沉到 `references/` 按需读取。所有文件之间的一致性由 `scripts/check-skills.mjs` 兜底。分层细节与引用规则见 [ARCHITECTURE.md](ARCHITECTURE.md)。

## 技能清单

| 技能 | 用途 |
|---|---|
| `project-docs` | 初始化 / 更新项目文档体系：生成 `AGENTS.md` 与 `docs/` 子文档，按需产出 README、API 参考等 |
| `work-daily-report` | 从 git 提交历史生成本人每日进度总结，只统计本人提交、只讲进度 |
| `openidea-plugin-release` | OpenIDEA 插件开发、调试、签名打包、GitHub Release 与社区市场上架 |

## 维护流程

新增技能：

1. 在 `skills/` 下创建 `kebab-case` 目录
2. 编写 `SKILL.md`，frontmatter `name` 与目录名一致
3. 按 `SKILL.md` → Description → Instructions → Prompt Template → Examples → Notes 结构组织内容
4. 更新 `README.md` 的技能列表与目录结构
5. 运行 `node scripts/check-skills.mjs` 自检

修改技能：

1. 编辑对应 `SKILL.md` 或 `references/` 下的文件，遵守单一来源原则
2. 运行 `node scripts/check-skills.mjs`
3. 按 `fixtures/EXPECTED.md` 对照典型案例产出
4. 在 `CHANGELOG.md` 记录变更

## 注意事项

- `fixtures/` 下的 `package.json` 等文件属于样例数据，不受仓库工具链管理
- 仓库不使用分支保护、PR 模板或 CI 配置，当前校验依赖本地手动执行
