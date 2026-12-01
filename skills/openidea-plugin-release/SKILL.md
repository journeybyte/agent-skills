---
name: openidea-plugin-release
description: OpenIDEA 插件开发、移植、本地调试、签名打包、GitHub Release 与社区市场上架技能。用户要开发/发布 OpenIDEA 插件、移植 VS Code 主题、生成 .oiplugin、登记 l0ng-ai/openidea-plugins 或排查插件 API/图标/签名/PR 问题时使用。不用于普通前端项目开发。
---

# OpenIDEA Plugin Release

## Description

把 OpenIDEA 插件从源码目录带到社区市场。覆盖两类插件：

- **纯数据插件**：颜色主题、图标主题、语言定义。无 Rust、无 WASM、无需构建、无能力声明。
- **WASM 插件**：命令、补全、工具窗口等。需要 SDK、能力声明、`cargo test` 与 `openidea-plugin build`。

发布链路固定为：本地校验 → 签名 `.oiplugin` → GitHub Release → `l0ng-ai/openidea-plugins` PR → CI 与维护者审核。

## 执行权限与影响范围

- 需要：读取插件目录与 Git 状态、运行 `openidea-plugin check`、必要时运行 Rust/Python 脚本。
- 不需要：修改无关项目文件、全局安装工具、改 IDE 设置。
- 私钥只留在本地，不提交、不打印、不上传 Release。
- 创建 Release、上传附件、提交 PR 属于外部动作，必须先得到用户明确确认。
- 本机无 `openidea-plugin` CLI 且只需打包纯数据主题时，可使用 `scripts/pack_openidea.py` 兜底。

## Instructions

1. **判定插件类型**：主题/图标主题/语言走数据插件；命令、补全、工具窗口走 WASM 插件。
2. **选择工具链**：CLI 版本用 `--tag v<version>` 与目标 IDE 对齐；无 CLI 时使用本技能脚本。
3. **开发与校验**：数据插件校验 `plugin.toml` 与主题 JSON；WASM 插件先 `cargo test`，再 `openidea-plugin build`。
4. **本地运行**：用 `openidea-plugin link` 或项目 `.openidea/plugins/<id>/`，在设置中授权并 Reload Plugins。
5. **打包签名**：`plugin.toml` 必须在包内且参与 BLAKE3 摘要；Ed25519 签名必须自验证。
6. **发布**：建 `v<version>` Release，上传包，记录 SHA-256；向登记仓库提交 publisher 与 plugin 条目。
7. **排错**：按 `references/troubleshooting.md` 处理 API、图标、包内容、SSH、PR CI 问题。

完整流程见 Prompt Template；细节按需读取 references。

## Prompt Template

````markdown
### Step 1: 路由

- 用户要做主题、图标主题、语言：选纯数据插件路线。
- 用户要做命令、补全、诊断、工具窗口：选 WASM 插件路线。
- 用户只问安装/切换主题：给出 Settings › Plugins 安装步骤，不进入发布流程。

### Step 2: 准备与校验

- 安装 Rust 时用 rustup。WASM 构建需要 `wasm32-wasip2` target。
- 安装 CLI：`cargo install --locked --git https://github.com/l0ng-ai/openidea ide-host --bin openidea-plugin --tag v<version>`。
- 检查 `openidea-plugin --version` 与目标 IDE API。
- `openidea-plugin check <dir>` 必须作为发布前必做项。
- WASM 插件执行 `cargo test` 与 `openidea-plugin build`；数据插件不执行 build。

### Step 3: 清单与主题

- `id` 格式 `<publisher>.<name>`，publisher 前缀必须与签名者一致。
- 图标必须是 UTF-8 SVG，`icon` 需要 `engines.openidea = "^1.2"`。
- `categories` 最多 3 个；主题类插件用 `themes`。
- VS Code 主题移植时保留上游版权，映射 `colors` 到 UI/editor token，`tokenColors` 到 syntax token。
- 未知顶层字段、路径越界、无效贡献点都会让包被拒绝。

### Step 4: 本地运行

- `openidea-plugin link` 写入 IDE 插件目录的 `links.json`。
- 使用 `openidea-plugin links` / `unlink` 管理链接插件。
- `$OPENIDEA_PLUGINS_DIR` 可覆盖插件目录。
- 修改后 Reload Plugins；代码插件每次 build 后重载。
- 新版本要求更多能力时，用户需重新授权。

### 版本节奏（重要）

- **不要因为改了文件就升 `version`。** 版本号是发布决策，不是编辑的副作用。改源码、提交代码，`plugin.toml` 的 `version` 与 `change-notes` 保持不动。
- **只有用户明确说「发版 / 发布 / 推个版本」时才升级**，一次升级覆盖这一批所有改动，`change-notes` 写成一条汇总。
- **版本号可以跳跃。** 本地只保留一个高于线上版本号的值（线上 1.0.0 → 本地 1.0.1，或直接 1.1.0）。不要为同一轮迭代走 1.0.1 → 1.0.2 → 1.0.3。
- 要让纯数据插件的改动立刻生效，用 Reload Plugins，**不要用升版本号来触发重载**。
- 若已经误升多次但尚未发布（无 Release、无市场登记），用 `git reset --soft <已发布提交>` 合并成一条提交，改回 `已发布+1`，删除多余包，再 `git push --force-with-lease`。已发布的版本号不可回退。

### Step 5: 打包与签名

优先使用 CLI：

```sh
openidea-plugin keygen <publisher>.key
openidea-plugin pack . --key <publisher>.key --publisher <publisher>
openidea-plugin check <publisher>.<name>-<version>.oiplugin
```

无 CLI 时使用：

```sh
python scripts/keygen_openidea.py <publisher>.key
python scripts/pack_openidea.py <plugin-dir> --key <publisher>.key --publisher <publisher>
```

打包必须满足：

- zip 内含 `plugin.toml`、贡献引用文件、`LICENSE` / `README.md`（如存在）、`SIGNATURE.json`。
- BLAKE3 摘要覆盖贡献引用文件与 `plugin.toml`，不覆盖 LICENSE / README / SIGNATURE。
- 签名消息为 `openidea-plugin/1\n<id>\n<version>\n<digest>`。
- 发布前记录包 SHA-256。

### Step 6: 发布到市场

- 在源码仓库建 `v<version>` Release，上传签名包。
- 验证 Release 下载 URL 返回 HTTP 200。
- 复制 `assets/publisher.toml.tmpl` 与 `assets/plugin-entry.toml.tmpl`。
- 新发布者填 `publishers/<publisher>.toml`；新插件填 `plugins/<publisher>.<name>.toml`。
- 用 `assets/PR_body.md.tmpl` 写 PR 描述。
- PR 目标是 `l0ng-ai/openidea-plugins`。
- 包重建后必须同步更新 registry 文件、PR 描述与 Release 附件，旧 SHA-256 不再有效。

### Step 7: 验证完成

- `openidea-plugin check <package>` 通过。
- 签名公钥与 publisher 条目一致。
- Release asset 可下载，SHA-256 与 registry 一致。
- PR CI 通过；新发布者/新插件需维护者审核。
````

## Examples

- `把 Dracula VS Code 主题移植成 OpenIDEA 插件并发布` → 数据插件路线，生成主题 JSON、SVG 图标、签名包、Release 与登记 PR。
- `帮我本地安装 OpenIDEA 插件` → 只给安装步骤；不创建 Release。
- `openidea-plugin check 报 icon is new in plugin API 1.2` → 提高 `engines.openidea`。
- `PR CI 报 oiplugin 缺少 plugin.toml` → 重新打包，确保清单在 zip 内且参与摘要。
- `CI 失败后我重建了包` → 更新 SHA-256、Release 附件和 PR 描述，再推送新 commit。

## Notes

- 官方文档入口与抓取方法：`references/official-docs.md`
- 主题文件、Manifest 子集、VS Code 映射、本地开发：`references/development.md`
- Manifest 全字段、能力、贡献点、MockHost、check、日志：`references/manifest-and-testing.md`
- `engines.openidea` 与组件 API 的双版本兼容：`references/versioning.md`
- `.oiplugin` 格式、签名算法、兜底打包脚本：`references/packaging.md`
- Release、登记仓库条目、PR 与审核规则：`references/marketplace.md`
- 实测错误与修复：`references/troubleshooting.md`
- 脚本位于 `scripts/`：抓取官方文档、生成密钥、打包签名、创建 Release。
- 模板位于 `assets/`：publisher 条目、plugin 条目、PR 描述。
