# agent-skills

AI Agent 技能集合，为智能助手提供可扩展的专业能力。

## 📁 项目结构

```
agent-skills/
├── skills/                          # 技能目录
│   ├── project-docs/                # 项目文档维护技能
│   │   ├── SKILL.md                # 技能定义文件
│   │   └── references/
│   │       ├── behavior.md         # 行为准则原文（原样嵌入 AGENTS.md）
│   │       ├── examples.md         # 输出示例（按需加载）
│   │       ├── feedback.md         # 反馈格式（按需加载）
│   │       ├── products.md         # 扩展产物内容规则（按需加载）
│   │       ├── profiles.md         # 仓库画像与文档档位（按需加载）
│   │       └── quickref.md         # 触发说法与高频问题速查（按需加载）
│   ├── work-daily-report/           # 工作日报生成技能
│   │   └── SKILL.md                # 技能定义文件
│   └── openidea-plugin-release/     # OpenIDEA 插件发布技能
│       ├── SKILL.md                # 技能定义文件
│       ├── references/             # 官方文档对比与按需细则
│       │   ├── official-docs.md
│       │   ├── development.md
│       │   ├── manifest-and-testing.md
│       │   ├── versioning.md
│       │   ├── packaging.md
│       │   ├── marketplace.md
│       │   └── troubleshooting.md
│       ├── scripts/                # 文档抓取与发布辅助脚本
│       │   ├── fetch_openidea_docs.py
│       │   ├── keygen_openidea.py
│       │   ├── pack_openidea.py
│       │   └── github_release.py
│       └── assets/                 # 登记条目与 PR 模板
│           ├── publisher.toml.tmpl
│           ├── plugin-entry.toml.tmpl
│           └── PR_body.md.tmpl
├── scripts/                         # 仓库自检脚本
│   └── check-skills.mjs            # 校验技能文档结构与引用一致性
├── fixtures/                        # 典型案例样例
│   ├── EXPECTED.md                 # 各样例的期望产出清单
│   ├── l1-monorepo/                # L1 + monorepo 示例仓库
│   ├── l1-vue-app/                 # L1 精简示例仓库
│   └── l3-lib/                     # L3 对外示例仓库
├── LICENSE                          # MIT许可证
├── CHANGELOG.md                     # 技能更新说明
└── README.md                        # 项目说明文档
```

## 🛠️ 可用技能

### project-docs

**通用项目文档技能（面向人类与 AI）**

自动分析项目，生成或更新包含行为准则、场景化导航的 AGENTS.md 及配套子文档；按需生成 README 与 API 参考文档。适用于任何技术栈的项目。

**功能特点：**

- 自动识别技术栈（Vue/React/Node等）
- 生成 AGENTS.md 主索引文档（含行为准则 + AI工作原则 + 场景导航）
- 创建 docs/ 目录下的配套子文档
- 按仓库画像选择 L1/L2/L3 文档档位：精简、团队、对外，默认最低档
- 支持编写 README 与 API 参考文档：可单独生成，也可随项目文档任务一并产出
- 行为准则固定原文（`references/behavior.md`）逐字嵌入，确保各项目 AGENTS.md 一致

### work-daily-report

**工作日报生成技能**

按日期区间从 git 提交历史生成用户本人的每日进度总结：只统计本人提交、每日一句话、只讲进度不讲技术细节。适用于任意技术栈、单仓库或 monorepo 多子仓库。

**功能特点：**

- 自动识别仓库形态：向上定位最顶层仓库根，并纳入其一级子目录中独立的子仓库
- 按 `git config` 的作者标识过滤，只统计本人提交
- 按自然日归并，跨仓库、跨主题的提交合并成一句
- 只输出当日有本人提交的日期；无提交日不占行、不补写、不推测
- 输出每日进度表与区间主线，过滤文件名、接口、参数等技术细节

### openidea-plugin-release

**OpenIDEA 插件开发与发布技能**

覆盖数据插件（主题/图标主题/语言）和 WASM 插件（命令/补全/工具窗口）：本地校验、link 调试、签名打包、GitHub Release、社区登记仓库 PR 与排错。

**功能特点：**

- 区分纯数据插件与 WASM 插件，给出不同工具链路线
- 内置 VS Code 主题向 OpenIDEA 映射规则
- 支持文件/文件夹图标主题（`contributes.iconThemes`）：字段白名单、映射上限、SVG 净化与 VS Code 图标主题移植（`references/icon-themes.md`）
- 支持 `openidea-plugin` CLI 与无 CLI 环境下的 Python 兜底打包脚本
- 覆盖 `engines.openidea`、组件 API、图标 SVG、签名、摘要与 Release 校验
- 提供 `publishers/*.toml`、`plugins/*.toml` 与 PR 描述模板
- 记录真实发布过程中遇到的 CI 失败与修复方式

## 🚀 使用方法

### 安装技能

通过 [skills.sh](https://skills.sh/) 提供的 Skills CLI 安装：

```bash
# 安装全部技能
npx skills add journeybyte/agent-skills

# 只安装指定技能
npx skills add journeybyte/agent-skills@project-docs
npx skills add journeybyte/agent-skills@work-daily-report
npx skills add journeybyte/agent-skills@openidea-plugin-release
```

可选参数：

- `-g`：安装到用户级目录（全局可用）
- `-y`：跳过安装确认提示

如需更新已安装技能：

```bash
npx skills check    # 检查更新
npx skills update   # 更新全部已安装技能
```

### 在 Trae IDE 中使用

1. 打开 Trae IDE
2. 在对话中激活技能，例如：
   ```
   初始化项目文档
   ```
3. 技能将自动分析当前项目
4. 生成完整的文档体系

### 本地开发

如果需要修改或扩展技能：

1. 编辑对应技能目录下的 `SKILL.md` 文件
2. 确保遵循技能规范（见下文）
3. 运行 `node scripts/check-skills.mjs` 校验结构与引用一致性
4. 按 `fixtures/EXPECTED.md` 对照典型案例的产出
5. 提交更改

## 📖 技能规范

所有技能必须符合以下规范：

### 必需结构

```
---
name: <技能名称>           # 必须与目录名一致
description: <简短描述>    # 说明技能用途和触发场景
---

# <技能标题>

## Description
详细的功能描述

## Instructions
执行步骤概要

## Prompt Template
详细提示词模板

## Examples
使用示例

## Notes
补充说明
```

### 命名规范

- 目录名：`kebab-case`（如 `project-docs`）
- YAML name：与目录名一致
- 文件名：必须为 `SKILL.md`

### 内容要求

1. **清晰的范围定义** - 明确技能的功能边界
2. **触发词融入 description** - frontmatter description 是主要触发机制
3. **Instructions 精简为概要** - 详细步骤放 Prompt Template
4. **单一来源原则** - 同一约束只在一处定义，其他位置引用
5. **实用的示例** - 展示典型使用场景

## 📝 添加新技能

1. 在 `skills/` 目录下创建新目录
2. 编写 `SKILL.md` 文件
3. 包含完整的 YAML frontmatter
4. 遵循上述规范结构
5. 更新本 README 的技能列表

## 🔧 工具链

- **包管理**: pnpm
- **许可证**: MIT License
- **版权**: Copyright (c) 2026 Zenith·Journey

## 📄 许可证

本项目采用 MIT License - 详见 [LICENSE](LICENSE) 文件

---
