# 文档自检规则

仓库唯一的自动化校验是 `scripts/check-skills.mjs`：递归扫描根目录下全部 `.md` 与 `.mjs`（跳过 `node_modules`、`.git`、`dist`、`build`、`coverage`），按下列 8 项规则检查，失败时以非零退出码结束并逐条打印文件与原因。

## 校验项

| # | 规则 | 判定依据 |
|---|---|---|
| 1 | frontmatter 完整 | 每个 `skills/<name>/SKILL.md` 有 YAML frontmatter，含 `description`，`name` 与目录名一致 |
| 2 | 引用存在 | `skills/` 内文档提到的 `references/*.md`，以及 `behavior` / `examples` / `feedback` / `products` / `profiles` / `quickref` 等文件名，必须在 `references/` 下存在 |
| 3 | 代码围栏成对 | 单个 Markdown 中连续三个反引号出现的次数为偶数 |
| 4 | 表格列数一致 | 同一张表内以 `\|` 分隔的列数相同（转义 `\|` 不计；代码围栏内的示例表格不参与） |
| 5 | 状态前缀齐全 | `references/feedback.md` 必须定义 `[未动]` `[修订]` `[新增]` `[已删除]` `[重写]` `[降级]` |
| 6 | 交付摘要项数 | `references/examples.md` 中每个交付摘要块：含「模式与档位」时编号须为 1–6，否则只允许 2、6 |
| 7 | README 登记完整 | `README.md` 必须提到 `skills/` 下所有 `references/` 文件、`scripts/` 下所有文件，并说明 `check-skills.mjs` 用法 |
| 8 | 行为准则独立成文件 | `skills/project-docs/references/behavior.md` 存在，且 `skills/project-docs/SKILL.md` 引用了它 |

## 运行方式

```bash
node scripts/check-skills.mjs
```

- 通过：输出 `自检通过：N 个文件`
- 失败：输出 `自检失败，共 N 项` 并逐条列出 `<相对路径>: <原因>`
- 脚本无参数、无第三方依赖，可在任意工作目录执行

## 失败处理

| 失败项 | 常见原因 | 处理 |
|---|---|---|
| 1 | 新建目录后未改 `name`，或复制了别的技能文件 | 改 frontmatter 的 `name` 与目录名对齐 |
| 2 | 删改或重命名了 `references/` 下的文件 | 同步修改引用处或补回文件 |
| 3 | 示例中只写了开头围栏 | 补全结束围栏 |
| 4 | 表格单元格内含未转义的 `\|` | 转义为 `\|` 或调整列数 |
| 5 | 新增前缀后未写入 `feedback.md` | 在状态前缀表中补定义 |
| 6 | 示例交付摘要漏项或多了非编号列表 | 按 `feedback.md` 的项数约定补齐 |
| 7 | 新增 `references/` 文件或脚本未登记 | 在 `README.md` 对应位置登记 |
| 8 | 改动了 `behavior.md` 路径或引用写法 | 恢复 `references/behavior.md` 引用 |

## fixtures 对照

自检只覆盖结构一致性，不校验技能实际产出质量。产出质量按 [fixtures/EXPECTED.md](../fixtures/EXPECTED.md) 对照：

| 样例 | 档位 | 期望产出 |
|---|---|---|
| `fixtures/l1-vue-app/` | L1 | `AGENTS.md`、`docs/PROJECT.md`、`docs/COMPONENT.md`、`docs/API_CONVENTIONS.md` |
| `fixtures/l1-monorepo/` | L1 + monorepo | 根 `AGENTS.md`、根 `docs/PROJECT.md`、各包 `docs/PROJECT.md` 与 `docs/COMPONENT.md` |
| `fixtures/l3-lib/` | L3 | 基线 + `README.md`、`SECURITY.md`、`CHANGELOG.md`、`docs/API_REFERENCE.md` |

对 fixture 执行技能后，实际产出必须落在固定命名白名单内，且不得出现 `EXPECTED.md` 列出的「不应生成」文件。
