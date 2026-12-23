# 00　基线测试

输入见 [R04-inputs.json](R04-inputs.json)。在主目录内分别通过 Git 归档提取框架与应用提交，保持相对依赖关系。测试专用 HOME、TMPDIR、EKO_DATA_DIR、TS_RS_EXPORT_DIR 与 target 均位于本批独立目录。每批五个构建任务，dev/test 调试信息关闭。

应用基线测试命令为 `cargo test --locked -p echo-agent-app-core --features channels,test-utils --test architecture_contracts --test architecture_queries -- --test-threads=1`。自然退出 0，前者 6 项、后者 4 项通过，均无忽略或过滤。场景含事务回滚、重试、晚到结果、会话再入、旧进程恢复、查询身份与隔离。原始日志在主目录 `.worktrees/r04-local-20261221/logs/baseline-app.log`。读者核查为空，执行 cargo clean 清理本次基线 target，退出 0。该结果只对应改动前的两个测试目标。
