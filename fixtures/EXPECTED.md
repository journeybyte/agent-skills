# 典型案例样例

用于验证技能在典型仓库上的产出是否稳定。用法：对某个 fixture 目录执行技能（初始化模式），把实际产出与本文件记录的期望清单逐项对照；文档名必须落在固定映射表白名单内。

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
