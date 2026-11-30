# 典型案例样例

用于验证技能在典型仓库上的产出是否稳定。用法：对 fixture 目录执行技能（覆盖初始化、更新、单产物、重写场景），把实际产出与本文件记录的期望清单逐项对照；文档名必须落在固定映射表白名单内。

## l1-vue-app（L1 精简）

仓库特征：Vue 应用、有组件目录与请求封装、无团队/对外信号。

期望产出：

| 文件 | 来源规则 |
|---|---|
| AGENTS.md | 固定基线 |
| docs/PROJECT.md | 固定基线 |
| docs/COMPONENT.md | 映射表：组件/模块复用 |
| docs/API_CONVENTIONS.md | 映射表：接口请求约定 |

不应生成：README.md、CONTRIBUTING.md、SECURITY.md、CHANGELOG.md、docs/API_REFERENCE.md、docs/DATA_MODEL.md、docs/VALIDATION.md、docs/ARCHITECTURE.md。

## l3-lib（L3 对外）

仓库特征：非 private 的库、有 exports/types、LICENSE、SECURITY、CHANGELOG、发布流水线，用户说明开源。

期望产出：

| 文件 | 来源规则 |
|---|---|
| AGENTS.md | 固定基线 |
| docs/PROJECT.md | 固定基线 |
| README.md | L3 档位 |
| SECURITY.md | L3 档位（已有则 `[修订]`） |
| CHANGELOG.md | L3 档位（已有则 `[修订]`） |
| docs/API_REFERENCE.md | L3 档位且能从导出面确认 API |

档位断言：交付摘要第 1 项为 L3，触发依据列出开源说明与发布配置。

## l1-monorepo（L1 精简 + monorepo）

仓库特征：pnpm workspace，`packages/app` 与 `packages/shared` 两个包；两包各自存在包内组件复用，且 app 跨包引用 shared 组件；无请求封装、无团队/对外信号。

期望产出：

| 文件 | 来源规则 |
|---|---|
| AGENTS.md | 固定基线（根） |
| docs/PROJECT.md | 固定基线（根，只保留总览与各包链接） |
| packages/app/docs/PROJECT.md | monorepo 包级概览 |
| packages/app/docs/COMPONENT.md | 映射表：组件/模块复用，按包边界执行 |
| packages/shared/docs/PROJECT.md | monorepo 包级概览 |
| packages/shared/docs/COMPONENT.md | 映射表：组件/模块复用，按包边界执行 |

不应生成：根 `docs/COMPONENT.md`（领域文档就近存放，不在根重复）、`docs/API_CONVENTIONS.md`（两包均无请求封装）、README.md、CONTRIBUTING.md、SECURITY.md、CHANGELOG.md、docs/API_REFERENCE.md。

导航断言：根 AGENTS.md 的场景导航表收录各包子文档，路径为相对根目录的实际路径（如 `packages/app/docs/COMPONENT.md`）。

## 更新场景（基于 l1-vue-app）

操作：在该 fixture 已生成全套文档后执行更新——`package.json` 新增 1 个依赖，`src/` 新增 `utils/` 目录，组件目录与请求封装不变。

期望：

| 文件 | 期望状态 |
|---|---|
| AGENTS.md | `[修订]`：技术栈概览补新增依赖，其余章节与原文逐字一致 |
| docs/PROJECT.md | `[修订]`：目录结构同步 `src/utils/` |
| docs/COMPONENT.md | `[未动]`：只列路径 |
| docs/API_CONVENTIONS.md | `[未动]`：只列路径 |

断言：第 3 项列出 2 条变更依据；不得出现 `[重写]`；未动文件不重复输出全文。

## 单产物场景（基于 l1-vue-app）

操作：在已有全套文档时只要求"写一份 README"。

期望：只新增 `README.md`，不新建 AGENTS.md 与 docs 子文档，不改动已有基线文档；交付摘要只输出第 2、6 项。

## 重写场景（基于 l1-vue-app）

操作：删除 `src/components/` 后要求"从零重建文档"。

期望：

| 文件 | 期望状态 |
|---|---|
| AGENTS.md | `[重写]`：按当前结构整体重新生成 |
| docs/PROJECT.md | `[重写]` |
| docs/API_CONVENTIONS.md | `[重写]`：旧文档中仅存的手写约定先确认再迁移 |
| docs/COMPONENT.md | `[已删除]`：组件目录已移除 |

断言：第 4 项列出重写原因；场景导航表不再包含 `docs/COMPONENT.md`。
