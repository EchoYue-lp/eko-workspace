# Echo R01 恢复台账

2026-12-18T23:53:03+08:00

2026-12-21 更新，43/43 本地交付。详见 [验收记录](../validation/delivery.md)。

工作卡按各自交付条件核验。00～02 的验证限于基线、资料对照、离线例对与合成 SQL。03 的定向验证与 V01～V16 最终签收分别记录。blocked 表示前置工作未交付，不代表该卡曾经执行失败。未取得出口的执行保持 unknown。

| 卡 | 所属 | 工作 | 状态 | 核验或阻塞原因 |
|---|---|---|---|---|
| 00a | Q | 冻结对照输入与计量口径 | completed | 基线、夹具和失败对照，性能未签 |
| 00b | I | 确认唯一写入边界 | completed | 占用、写入范围和各组接单 |
| 01a | D | Run 与调用数据字典 | completed | 19 类记录与删除、晚到约束 |
| 01b | S | 定时命令与真值表 | completed | 共用请求、回执、冲突与未知 |
| 01c | M | 五渠道协议差异 | completed | 五渠道对照、三组例对和旧消息 ID |
| 01d | R | 装配与实际执行点 | completed | 作用域、启动、获取与物理释放 |
| 01e | U | 界面与 IPC 消费合同 | completed | 70 个不同的 IPC 请求结果例对 |
| 02a | D | 运行表和查询方案 | completed | 三档合成查询、写放大和候选键 |
| 02b | F | 框架公开接缝 | completed | 框架兼容接口和 C12 调用证据 |
| 02c | E | 内容引用与审核账本清单 | completed | 33 条内容外键、嵌套根及拒绝样例 |
| 02d | I | 版本与跨库决策预案 | completed | 四格矩阵和回退清单，未做旧库迁移 |
| 03a | D | 去掉按会话读取全库 | completed | 按会话查询、两条定位与删除保护 |
| 03b | F | 按主键定位 FTS 旧行 | completed | 8 项检索回归，含三档成本 |
| 03c | R | 确认写入和模型调用许可 | completed | 应用核心 87/87，原 86 项保序。独立物理写入饱和、等待取消、再入与归零。 |
| 03d | S | 阻止新正文投到旧目标 | completed | 调度两个入口、取消、未决触发 |
| 03e | M | 隔离管理锁和发送 | completed | 通知重连、队列、领取与恢复 |
| 03f | E | 保留候选读取失败与版本 | completed | 预检、失效、原号查询与投影恢复 |
| X1 | I | 接口冻结与第一批集成 | completed | 冻结 12 个语义合同，24 个例对，5 个接线文件和 41 个工作树文件摘要复核。独立核对 87 条原始出口及消费方证据。 |
| 04a | D | 收敛 Run 头、详情与残余状态 | completed | batch-08：四字段 RunSummary 摘要查询 + occurrence/recovery 接线；核心 6/6，扩大回归 121/121。 |
| 05a | F | 提供框架中立调度和发送接缝 | completed | W05 联合验证通过（见 w05-check-01/results-summary.json） |
| 05c | M | 统一渠道目标和投递回执 | completed | W05 联合验证通过（见 w05-check-01/results-summary.json） |
| 06a | R | 统一真实工具目录装配 | completed | W05 联合验证通过（见 w05-check-01/results-summary.json） |
| 06b | I | 拆出应用装配及作用域访问 | completed | W05 联合验证通过（见 w05-check-01/results-summary.json） |
| 08a | E | 拆分审核和技能生命周期 | completed | W05 联合验证通过（见 w05-check-01/results-summary.json） |
| 04b | D | 落实 Agent 会话与调用身份 | completed | batch-02：G1/G2/G3 + native source 补丁；6 新测试与回归通过 |
| 04c | R | 对接实际调用与资源结算 | completed | W06 batch 验证通过（见 w06-check-01/results-summary.json） |
| 05b | S | 统一任务管理和通知绑定 | completed | W06 batch 验证通过（见 w06-check-01/results-summary.json） |
| 06c | M | 拆分渠道运行时 | completed | W06 batch 验证通过（见 w06-check-01/results-summary.json） |
| 08b | E | 登记内容根与嵌套引用 | completed | W06 batch 验证通过（见 w06-check-01/results-summary.json） |
| 08c | F | 内容池只读盘点与隔离回收试验 | completed | W06 batch 验证通过（见 w06-check-01/results-summary.json） |
| 04d | Q | 验证调用链重启和交错 | completed | W07 验证通过（见 w07-check-01/results-summary.json） |
| 05d | U | Tauri 和 React 只消费统一结果 | completed | W07 验证通过（见 w07-check-01/results-summary.json） |
| 05e | D | 闭合终态到通知接纳的崩溃窗口 | completed | W07 验证通过（见 w07-check-01/results-summary.json） |
| 07a | R | 统一对话执行和 Turn 结算 | completed | W07 验证通过（见 w07-check-01/results-summary.json） |
| 07b | D | 拆开写入、展示、回放和保留 | completed | W08 验证通过（见 w08-check-01/results-summary.json） |
| 07c | R | 区分工具明细与诊断摘要 | completed | W08 验证通过（见 w08-check-01/results-summary.json） |
| 07d | U | 界面按原作用域读写 | completed | W08 验证通过（见 w08-check-01/results-summary.json） |
| 08d | I | 拼接新根备份与独立恢复 | completed | W08 验证通过（见 w08-check-01/results-summary.json） |
| 06d | I | 切换真实组合根与退出顺序 | completed | W09 验证通过（见 w09-check-01/results-summary.json） |
| X2 | I | 合并前接口联调和移交 | completed | R01-X2-1 输入清单（validation/x2-inputs.json） |
| 09a | Q | 固定版本统一功能验收 | completed | 统一复跑与证据绑定 |
| 09b | Q | 安静执行原规模性能 | completed | 原规模两轮及混压 |
| 09c | I | 整理交付和后续事项 | completed | 交付记录与 R03 本地归档 |

## 恢复后的决策

| 状态 | 数量 | 范围 |
|---|---:|---|
| completed | 43 | 含 09a、09b 和 09c |
| ready | 0 | 无 |
| blocked | 0 | 无 |
| unknown | 0 | 卡片状态可判定。外部 IDE 的真实退出码仍未知，未采作证据 |

## 先前 X2 窗口的历史状态

**当时下一张 09a。** X2 已发布 R01-X2-1（40/43）；09a 依赖已满足。

**未关闭的风险。** 格式 11 的定义和收件人不能保证同一事务原子成功。旧请求不带页面原控制修订，显式解除可能暂停后失败，无法确认的发送不自动重试。工作区全量工具预算、五渠道真实收件、独立恢复及原规模性能未验。5 路写入为隔离临时目录，模型用例是受控客户端。跨域同名输入与真实多工作区同时施压分别验收。

**证据范围。** 03c 的 04 和 06 副本未直接采用。07 批额外查阅了范围外的只读源码，未产生产品修改；09 批把核验收回到单文件。08 批的测试曾重复定义，第 10 批只修测试区，第 11 批只读复核，第 12 批新 target 的 87/87、逐项日志摘要和清理出口均核过。中止的会话不补记成功。旧批次记录保留，早期运行的资格不追认为恢复期的完整验证。

## X1 交接

参见[接口冻结表](x1.md)和 X1/batch-02/verify-02.log。首次核验脚本未考虑第 8 项的中间输出，退出 1。复核按精确名称、单次命中、原始出口、日志摘要和通过数逐项检查，退出 0。X1 仅签集成切点，V01～V16 完整验收仍在后续。

## 中止与恢复

- F 的桌面准备、A 的入口接线、U 的兼容调用、I 的两次版本设计共 5 条原始失败已保存在 failed-turns.json。另一个接续来源的 02d 再次中断，见 other-recovery-turns.json，合计 6 个失败轮次。被中止的执行轮次无成功签收，独立成功轮次另计。02d 使用 Q 的独立评审，旧入口由 S 接，桌面调用方由兼任 U 的 F 交接，桌面验证按新批次记录。
- 批次路径相对主根 .echo-semantic/local/architecture-work，逐卡 handoff、退出凭据及读者记录见 active.json。初次复核只识别正常回执，遗漏错误回执，复核 02 用词与实际交接不一致。两次工具退出 1 均保留。复核 03 要求 70 个请求逐条具备预期及唯一正常或错误回执，校验指定超长参数缺失示例，退出 0。
- 工作树初次复核共 41 项改动，框架 3 项、应用 38 项，均与应用第 003 轮摘要一致。SDK 子仓和顶层 gitlink 不动。补核期间另有 3 个前端文件和 1 个 03c 测试文件变更，详见 post-restart-delta.json。未提交、未推送、未访问真实 GUI、用户数据或真实 IM。
- App 首次编译失败，第二轮 82/84，第三轮 84/84 并补测 2/2。前端原交接 49/49。另一个接续会话 W03-U/align-01 之后修改 3 处并验证 117/117，保存最初两次失败；11 个界面文件均比对新交接 SHA。框架 C12 第 2 轮 16/16，FTS 8/8 属此前的框架切点。不同切点不累计。
- 旧 00a target 因 Cargo 拒绝缺标记的清理保留。桌面首轮意外在隔离 HOME 触发工具链下载，后续使用本机固定版本。Tauri 验证的两条纯命令测试已过，另有 rust-objcopy 警告，清场因同样缺标记退出 101。约 3.1 GiB 和 9.5 GiB 两个旧 target 保留。03c 第 12 批首次离线源配置冲突退出 101，修正配置后同一尚未创建的绝对目标首次用于构建，正式编译、87 项和清理均为 0。
