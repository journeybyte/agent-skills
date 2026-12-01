# Changelog

本文件记录 `skills/` 下各技能的版本变更，格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

## [2026-12-01]

### 新增

- 新增 `openidea-plugin-release` 技能：覆盖 OpenIDEA 数据插件与 WASM 插件的开发、调试、签名打包、GitHub Release 与社区市场上架。
- 新增 7 份 references：`official-docs.md`、`development.md`、`manifest-and-testing.md`、`versioning.md`、`packaging.md`、`marketplace.md`、`troubleshooting.md`。
- 新增 4 个辅助脚本：`fetch_openidea_docs.py`、`keygen_openidea.py`、`pack_openidea.py`、`github_release.py`。
- 新增 publisher、plugin registry 条目与 PR 描述模板。
- README、docs/PROJECT.md、docs/ARCHITECTURE.md 同步登记新技能与目录结构。

## [2026-11-30]

### 新增

- 新增 `work-daily-report` 技能：按日期区间从 git 提交历史生成本人工作日报，只统计本人提交、每日一句话、只讲进度不讲技术细节。
- 支持单仓库与 monorepo：向上定位最顶层仓库根，并纳入其一级子目录中独立的子仓库；仓库间作者配置不一致时叠加并锚定 `--author` 过滤。
- 当日无本人提交的日期不出现在日报中，不依据前后提交推测补写。
- 输出规范固化禁用项：文件名、类/函数名、接口路径、字段名、阈值参数、版本号、commit 原文等一律不写入。
- README 同步新增技能结构与说明。

### 变更（project-docs）

- 行为准则原文下沉到 `references/behavior.md`，SKILL.md 只保留引用与逐字嵌入要求。
- 新增 `references/products.md`：README、API 参考等扩展产物的内容规则从 SKILL.md 下沉。
- 删除 Description 中重复的三种模式定义，模式判定只保留 Prompt Template Step 0。
- 合并「边界情况」与「常见问题与处理」为「异常与边界处理」表，新增 E1–E5 错误分类，E5 类问题合并为一次性提问。
- 状态前缀与交付摘要项数只在 `references/feedback.md` 定义，输出要求与 Step 6 改为引用。
- 合并权限与工具能力章节，新增执行预算：忽略依赖与产物目录、单文件 500KB 上限、单命令 10s 超时。
- `references/profiles.md` 补充国内托管平台（Gitee / Coding / AtomGit）与国内镜像源信号。
- 收敛重复规则：档位判定统一由 `references/profiles.md` 定义；扩展产物触发、monorepo 拆分、场景导航构建各保留单一出处，SKILL.md 只写引用。
- Step 0 由段落判定树改为「条件 → 模式」决策表；Instructions 前置为执行主干；`SKILL.md` 由 240 行精简到 200 行。
- 删除「输出要求」中的自我声明式冗余，篇幅约束合并为一张表；执行预算补全流程累计 60s 上限。
- 删除独立「反馈格式」与「Notes」分节，反馈引用并入 Instructions 与执行权限，示例与速查合并为一节。
- 新增「文档处理原则」小节，收纳保真义务、与实际不符时重写、用户说明冲突；异常表收敛为 8 条真实失败场景，E3 扫描降级补第 5 项反馈。
- 移除 Prompt Template 的代码围栏：Step 0–6 转为普通章节可按键导航，模板内表格纳入自检列数校验。
- 异常表补充多命中时的取舍规则（取限制更严项）；问题清单增加 E1–E5 类别列，统一异常标识。
- `fixtures/EXPECTED.md` 补充更新、单产物、重写三类场景断言。
- 新增 `fixtures/l1-monorepo` 样例：pnpm workspace 两包，覆盖按包边界就近存放与根导航收录的断言。

### 新增（工具链）

- 新增 `scripts/check-skills.mjs`：校验 frontmatter、references 引用、代码围栏、表格列数、状态前缀、交付摘要项数、README 登记与行为准则引用。
- 新增 `fixtures/` 典型案例（L1 Vue 应用、L1 monorepo、L3 开源库）与期望产出清单。

### 修复

- `fixtures/l1-monorepo` 的 shared 包补充包内组件复用（`IconButton.vue` 引用 `Button.vue`），使 `COMPONENT.md` 判定依据可稳定命中。
- `docs/PROJECT.md` 补登记 `fixtures/l1-monorepo/`；`README.md` 中行为准则来源改为 `references/behavior.md` 逐字嵌入。
- `references/examples.md` 的 Example 6、8 文件状态按相对路径排序，与 `feedback.md` 的分组排序约定一致。

### 验证

- `node scripts/check-skills.mjs` 通过，覆盖 18 个 Markdown 与脚本文件。

## [2026-11-26] - e2ae0cb

### 新增

- 新增 `references/feedback.md`：统一问题清单、6 项交付摘要、状态前缀（`[未动]` / `[修订]` / `[新增]` / `[已删除]`），`[降级]` 作为注记。
- Step 3 新增固定映射表与阈值：组件复用、接口约定、跨模块架构、数据模型（表 ≥3）、数据校验（规则 ≥3）。
- 新增动态文档命名白名单与 `UPPER_SNAKE_CASE.md` 规则；`api-conventions.md` 统一为 `API_CONVENTIONS.md`。
- 新增 monorepo 包边界拆分规则：包级概览写 `<package>/docs/PROJECT.md`，根导航收录各包文档。
- 新增单产物示例与 L2 团队仓库示例，覆盖 README、L2、L3 组合产物。

### 变更

- 反馈格式从 `SKILL.md` 下沉到 `references/feedback.md`，正文按需加载。
- `AGENTS.md` 改为固定骨架；80–120 行（L2 可到 140 行）改为参考值，不再作为硬性通过条件。
- README 上限由 100 行调整为 120 行，明确“必需章节优先，超出压缩目录与技术栈细节”。
- `description` 从 322 字符压缩到 148 字符，降低常驻上下文占用。
- 初始化/更新/单产物三种模式的交付摘要与状态前缀统一；单产物只输出第 2、6 项。
- 用户指定表外领域可按 `UPPER_SNAKE_CASE.md` 新增，不再强制并入 `docs/PROJECT.md`。
- 示例补齐交付摘要：Example 4/6/8/9 分别覆盖更新、初始化、L3、L2 场景。

### 修复

- 修正删除/重命名权限：覆盖 monorepo 包内 `docs/`；删除前确定待删清单，交付摘要说明结果。
- 修正“第 2、3 行”为“第 2、3 项”；`[降级]` 不再参与文件状态分组。
- 修正 L3 示例中已存在的 `SECURITY.md` / `CHANGELOG.md` 被误标为 `[新增]` 的问题。
- 修正命名白名单“不得超出”与用户指定新增领域规则的冲突。
- 统一 `docs/PROJECT.md` 路径写法与生成文档命名大小写。

### 兼容性

- 技能名与目录保持 `project-docs`。
- 更新模式遇到历史小写/连字符文件名（如 `component.md`）时沿用原名，不改名、不新建。
- 无破坏性接口变更；已安装用户重新拉取技能即可。

### 验证

- frontmatter `name` 与目录一致；`references/` 下 4 个文件（examples / feedback / profiles / quickref）均存在。
- 代码围栏成对；0 lint 错误。
- 5 个交付摘要块校验通过（4 个完整 6 项，1 个单产物 2/6 项）。
- 尚未在真实仓库执行 L1/L2/L3/monorepo 全流程测试。
