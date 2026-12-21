# 验证操作说明

[矩阵](matrix.md) · [风险出处](baseline.md) · [交接](../parallel/dispatch.md)

## 本次规划包可以立即验证的内容

进入解压后的专项目录。Python 3.9+ 标准库，SQLite 需支持 FTS5 和 pragma_table_list。`verify.py` 只读取本目录，`probe.py` 只建内存数据库。禁用 Python 字节码写入。未提供源码根时不会查找用户库或 Git。

```sh
python3 -B validation/verify.py
python3 -B validation/probe.py
python3 -B validation/verify.py --board parallel/active.json
python3 -B validation/verify.py --done 00a,00b
```

最后一行只模拟交付后的可开始任务，不写进度。可在主根内使用 `--root /绝对路径/lp-agent` 额外核对源码 SHA 和仓库 HEAD。源码比 R01 更新时明确列出偏差，保留原始计划和报告。

## 实施时的固定步骤

以下命令是实施期间的模板，本次文档交付没有执行 Rust、前端和发布矩阵。Q 先检查当前主根和子仓 AGENTS、工具链及 CI。确认同机所有在途批次和资源。每次选择一条真实验收命令执行，不要在多人同时编辑相关模块时运行。

```sh
# 从已核对的 lp-agent 根目录开始，命令在同一个 shell 中执行
ROOT="$(pwd -P)"
mkdir -p "$ROOT/.echo-semantic/local"
BATCH="$(mktemp -d "$ROOT/.echo-semantic/local/architecture-check-XXXXXXXX")"
export CARGO_TARGET_DIR="$BATCH/target"
export CARGO_BUILD_JOBS=5 CARGO_PROFILE_DEV_DEBUG=0 CARGO_PROFILE_TEST_DEBUG=0
export EKO_DATA_DIR="$BATCH/user" TS_RS_EXPORT_DIR="$BATCH/ts-rs/" TMPDIR="$BATCH/tmp"
mkdir -p "$EKO_DATA_DIR" "$TS_RS_EXPORT_DIR" "$TMPDIR"
df -k "$ROOT" > "$BATCH/disk-before.log"
```

创建目录失败立即停止，不允许空路径继续。检查可用空间不少于 5 GiB。另记 git SHA、dirty diff 摘要、目标平台、feature、profile、工具链、环境隔离路径和实际命令。示意函数要求唯一检查名，保留原始出口。

```sh
run_architecture_check() {
    local check_name="$1" rc
    shift
    test -n "$BATCH" && test -d "$BATCH" && test ! -e "$BATCH/$check_name.log" || return 2
    if "$@" > "$BATCH/$check_name.log" 2>&1; then rc=0; else rc=$?; fi
    printf '%s\n' "$rc" > "$BATCH/$check_name.exit"
    return "$rc"
}
```

### 针对性验证

```sh
cd "$ROOT/echo-agent"
run_architecture_check fw-schedule cargo test --locked -p echo_orchestration --all-features scheduler
run_architecture_check fw-consumer cargo test --locked -p echo_agent --no-default-features --features sqlite --test scheduler_sqlite_facade

cd "$ROOT/echo-agent-cli"
run_architecture_check app-contracts cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- scheduler:: weixin_cron:: weixin_delivery:: tool_exposure:: stream_storage --test-threads=1
run_architecture_check facade cargo test --locked -p echo-agent-app-core --test r4_app_core_modularization
run_architecture_check gui-compile cargo check --locked --no-default-features --features gui --bin echo-agent-tauri
run_architecture_check docs node scripts/check-docs-parity.mjs
```

用同配置的 `-- --list` 核对选择器和预期命中。零命中、ignored 或手工注入的成功不能代替实际通过。新加场景按本轮测试名记录，不能假设尚未存在的文件已经可跑。网络相关用受控 loopback、假凭据和隔离账号，不访问真实收件人。

### 固定功能和独立还原

在应用仓执行，验收目录必须此前不存在。手工指定 ignored 的顶层驱动，内部子进程探针由父驱动按原协议启动。

```sh
cd "$ROOT/echo-agent-cli"
run_architecture_check sqlite-accept env ECHO_SQLITE_ACCEPTANCE_ROOT="$BATCH/fresh" EKO_DATA_DIR="$BATCH/fresh/user" cargo test --locked -p echo-agent-app-core --features channels,test-utils --test sqlite_business_acceptance -- fresh_root_production_assembly --exact --ignored --nocapture --test-threads=1
run_architecture_check im-correctness cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- five_thousand_native_events_survive_completed_cold_restarts_once --nocapture --test-threads=1
```

原路径不可用的实验只操作自有夹具，先核对读者。固定输入和程序后用原接口读回原生消息、窗口、工具、审批、失败、SHA、FK、投递和工作区样本。严禁从旧用户数据拼接测试集。

### 安静性能

同源功能已通过后单独运行，不与构建、其他测试、日志整理或忙碌任务争用。先生成并保存真实程序摘要，重复执行时用新输出路径。

```sh
cd "$ROOT/echo-agent-cli"
run_architecture_check sqlite-scale env ECHO_SQLITE_PERFORMANCE_ROOT="$BATCH/scale" cargo test --locked -p echo-agent-app-core --features channels,test-utils --test sqlite_business_performance -- representative_business_history_matrix --exact --ignored --nocapture --test-threads=1
run_architecture_check im-pressure cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- real_http_backlog_keeps_5000_events_and_next_execution_alive --nocapture --test-threads=1
```

原 15 秒约束首轮结算，10 秒约束后继结算，20 秒约束原压力子进程等待。5000 指该混压用例的原始事件规模，不应宣称 5000 次平台实发。对比含准备时间和不含准备时间的成本，报告 DB、索引、WAL、SHM、外部文件及 RSS。性能输出仅对相同输入和平台有效。

### 前端、站点和交付

U 在应用仓使用 Python 3.9+ 的 `scripts/capture-current-wire.py`，按仓库 CI 读取其返回的环境文件，将捕获路径仅注入本批前端进程。保留原始 Rust 输出及来源；勿复制旧快照冒作本轮。进入 web-frontend 执行 `npx prettier --check "src/**/*.{ts,tsx}"`、`npm test`、`npm run build`。文档变动运行应用文档检查及控制测试。涉及官网时核对来源锚点和生成文件，再运行 `npm run verify`。已有来源不干净时不能伪造 clean 版本。

若另有合入请求，按当时各仓 AGENTS 和 CI 执行完整串行矩阵、条件特性、线上依赖检查和对应 main CI。保留原扫描器和策略出口。SDK Host、人工 GUI、真实 Provider 和设备收件需要各自证据。

### 关闭批次

原命令自然结束，确认退出码、日志、必要程序和 SHA 已存于 target 外。结合进程和文件检查确认没有读取者。只对本批创建、位置核实且未被共享的路径运行 `cargo clean --target-dir "$CARGO_TARGET_DIR"`，保存清理退出、清理前后 `df -k` 和剩余事项。不能清理他人 target 或原始失败。
