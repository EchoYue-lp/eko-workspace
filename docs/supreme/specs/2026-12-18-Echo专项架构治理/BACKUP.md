# 专项架构治理备份与恢复方式

[主入口](README.md) · [续接](continuation-prompt.md) · [验证](validation/runbook.md)

## R03 本地交付包

目录位于 lp-agent 主根下的 `.echo-semantic/local/architecture-backups/2026-12-21-R03/`。站点是未提交的工作树候选。以下文件均仅在本机，不能替代异地备份。

| 文件 | 范围 |
|---|---|
| `Echo-architecture-R03.zip` | 完整计划、细化设计、接口、数据库结构、验收与失败记录、状态、两轮性能样本、离线检查器、内层 SHA256SUMS |
| `Echo-source-candidate.zip` | 框架、应用、官网当前修改和新增文件的完整内容，以及各自相对 HEAD 的 binary diff、删除清单和 SHA。保留旧 HEAD 作为恢复基准，不含 SDK、个人数据、用户配置、测试数据库与可执行程序 |
| 两个同名 `.zip.sha256` | 原包完整性校验 |
| `restore-report.json` | 独立解压位置、大小、成员数、校验及复跑结果 |

原始日志、程序和合成测试库按 [验收索引](validation/qualification.json) 在主根独立保存。较早 14 个录制程序及原规模测量的 6 个合成库用 gzip 压缩，原路径追加 `.gz`。主根 `.echo-semantic/local/architecture-work/09c/r03/storage/` 的 `programs.jsonl` 和 `synthetic.jsonl` 保存原 SHA、压缩 SHA、大小与模式。在新目录解压并核对原 SHA。当前录制与五个集成程序未压缩。

在主根执行以下只读核对及独立解压。源码恢复只在新建目录对照 manifest 中的各仓基准复核。已修改文件使用完整副本或相应补丁二选一，新增文件另取 source，保留删除清单。禁止直接覆盖正在使用的仓库或用户数据。

```sh
set -eu
cd .echo-semantic/local/architecture-backups/2026-12-21-R03
shasum -a 256 -c Echo-architecture-R03.zip.sha256
shasum -a 256 -c Echo-source-candidate.zip.sha256
T="$(mktemp -d "$PWD/inspect-XXXXXXXX")"
python3 -B -m zipfile -e Echo-architecture-R03.zip "$T/plan"
python3 -B -m zipfile -e Echo-source-candidate.zip "$T/code"
(cd "$T/code" && shasum -a 256 -c SHA256SUMS)
cd "$T/plan/2026-12-18-Echo专项架构治理"
shasum -a 256 -c SHA256SUMS
python3 -B validation/verify.py --board parallel/active.json
python3 -B validation/probe.py
```

## R01 原始规划包

主根相对位置如下。备份是同机独立归档，未上传到外部存储，也没有复制工作区源码、真实数据库或用户凭据。

| 内容 | 位置 |
|---|---|
| 正式规划目录 | `docs/supreme/specs/2026-12-18-Echo专项架构治理/` |
| 目录内逐文件哈希 | `SHA256SUMS`（不含清单自身） |
| 备份目录 | `.echo-semantic/local/architecture-backups/2026-12-18-R01/` |
| 压缩包 | `Echo-architecture-20261218-R01.zip`，包含完整规划目录和内层清单 |
| 压缩包外层校验 | `Echo-architecture-20261218-R01.zip.sha256` |
| 首次还原记录 | 备份目录内的 `restore-report.json`，仅记录校验事实 |

## 还原

从 lp-agent 主根执行。先检查压缩包哈希和成员名，使用新的空目录，禁止覆盖当前设计。以下适用于本次自行生成、外层哈希已核对的包。

```sh
set -eu
ROOT="$(pwd -P)"
BACKUP="$ROOT/.echo-semantic/local/architecture-backups/2026-12-18-R01"
cd "$BACKUP"
shasum -a 256 -c Echo-architecture-20261218-R01.zip.sha256
python3 -B -m zipfile -l Echo-architecture-20261218-R01.zip
RESTORED="$(mktemp -d "$BACKUP/check-XXXXXXXX")"
python3 -B -m zipfile -e Echo-architecture-20261218-R01.zip "$RESTORED"
cd "$RESTORED/2026-12-18-Echo专项架构治理"
shasum -a 256 -c SHA256SUMS
python3 -B validation/verify.py
python3 -B validation/probe.py
```

解压包包含关联计划、接口示例、Mermaid 源图和可读的外键表，无需源仓即可查看及运行离线核对。若需验证 R01 设计锚点，向检查器提供可选参数 `--root "$ROOT"`。该检查核对记录的文件 SHA 与仓库版本，不能重建工程源码。

R01 是固定切点。将来的执行记录和计划变动另立 R02 等后继目录或归档，并更新相应内外哈希，禁止重签旧包。备份位于本机忽略目录，清理此目录前先保留需要的版本。


## 后继 R02 进行中快照

2026-12-19 的后继目录为 `.echo-semantic/local/architecture-backups/2026-12-19-R02/`。归档 `Echo-architecture-20261219-R02.zip` 保存 57 个规划、细化设计和执行记录文件，另含 `backup-manifest.json`。外层 SHA、逐文件 manifest 与解压校验记录位于同一目录，57/57 摘要一致，解压后的 verify 和 probe 退出 0。

R02 是 09a 修复阶段的进行中快照。原 R01 包和历史 SHA256SUMS 未修改。还原 R02 历史快照以其外层及 backup-manifest 中的实际摘要为准，不把原 R01 清单解释为后继文件的当前签名。后续完成版本另归档，不能覆盖这份快照。
