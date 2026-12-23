# R04 本地交付包与独立核对

本地提交阶段的原归档保存在 `.echo-semantic/local/architecture-backups/2026-12-23-R04/`，其源码索引绑定当时的本地提交。主线归档使用同级目录 `2026-12-23-R04-main/`。每个版本都用自身规划包内的脚本核对同一版本的源码包。归档仅在本机，未上传。

| 文件 | 内容与范围 |
|---|---|
| `Echo-R04-source.zip` | 四个实际 Git 根内已跟踪且存在、以及非忽略新增的源码、测试、文档与仓库配置，另有顶层 AGENTS、README、LICENSE、.gitmodules。内层清单记录各仓基准、修改、新增、删除和排除文件 |
| `Echo-R04-plan.zip` | 本次 R04 规划、交接、DDL、方案、方法和测试去向、验证台账、两轮测量及离线检查器。另保留父专项的 61 个已跟踪历史规划文件，原 SHA256SUMS 不变，只对应原切点 |
| `*.zip.sha256` | 分别记录两个 ZIP 完整摘要 |
| `restore-report.json`、`offline-verification.log` | 实际独立解压的目标与文件数、大小、校验、原文件权限恢复及离线核查结果 |

不含 .git、构建目标、node_modules、个人配置、用户数据库、测试数据根或登录凭据。框架的 `tests/fixtures/rsa-private.pem` 与 `rsa-public.pem` 两个未改动的测试密钥夹具不随源码包分发，基准和路径在清单中。若要复原完整 Git 仓，在原基准的独立副本保留这两项。应用已跟踪的环境示例和 Tauri 构建开关属于仓库源码。对于已删除的路径，应以清单的 `changes[仓库].deleted` 为准。不要把归档覆盖到在用的仓库或用户数据根。

## 核对步骤

在主目录执行以下命令。需要 Python 3.9 以上和支持 FTS5、pragma_table_list 的 SQLite。离线核查仅比较归档成员与结构，在内存中建库，不会打开生产数据。以 `-B` 禁止写入字节码。不要禁用 Python 断言。

```sh
set -eu
cd .echo-semantic/local/architecture-backups/2026-12-23-R04-main
shasum -a 256 -c Echo-R04-source.zip.sha256
shasum -a 256 -c Echo-R04-plan.zip.sha256
D="$(mktemp -d "$PWD/verify-XXXXXXXX")"
python3 -B -m zipfile -e Echo-R04-source.zip "$D/src"
python3 -B -m zipfile -e Echo-R04-plan.zip "$D/plan"
(cd "$D/src" && shasum -a 256 -c SHA256SUMS)
(cd "$D/plan" && shasum -a 256 -c SHA256SUMS)
python3 -B "$D/plan/docs/supreme/specs/2026-12-18-Echo专项架构治理/R04/verify_delivery.py" \
  --source-root "$D/src" --archives
```

解压目标保留原工作区相对路径。普通 Python 解压器不恢复可执行位，源码脚本的原权限在 `R04-MANIFEST.json` 的 `files[path].mode` 内。交付时的独立还原已逐项恢复并比对权限。两个包各自使用根级 `R04-MANIFEST.json` 与 `SHA256SUMS`，离线验证时请保持两个新目录分离。

## 原始证据位置

- 主目录 `.worktrees/r04-20261222/logs/` 留有原命令、起止时刻、输出、自然退出码、磁盘及输入摘要，`artifacts/` 保存实际程序及必要依赖描述。原失败不会被复验覆盖。
- `.echo-semantic/local/r04-20261222/` 保留合成空根、独立还原结果、冷恢复探针和组件样本，前端原始采集位于单独的 `frontend-wire-*` 目录。具体路径和摘要见[证据索引](evidence-summary.json)。
- 原交接使用的本地证据路径相对于工作区根目录。这些原始程序、原始日志与合成库不属于源码和规划包。离线检查验证摘要之间的对应关系，不会代替真实程序复跑。
