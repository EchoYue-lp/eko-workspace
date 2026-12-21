# R01 进度与决策记录

- 规划基线：R01
- 创建日期：2026-12-18
- 2026-12-21 R03 已完成 43/43 本地交付。无活跃或阻塞卡，未签真实环境、远端与发布。
- [当前清单](parallel/active.json) · [验收结果](validation/delivery.md) · [性能](validation/performance.md) · [备份](BACKUP.md)
- 基线定向测试 156 项通过，1 项原有忽略。完整资格按最终切点单列。
- 设计切点：lp-agent 47ecbb11、echo-agent dade7edf、echo-agent-cli 0315259d、echo-website 04a63b63
- 本记录由协调者独写。实际实施开始后，所有状态变化沿 [parallel/active.json](parallel/active.json) 和本文件追加，R01 设计正文不回写历史事实。

## 本次已核对的数据库事实

- 格式 11 内存建库：39 张普通表、303 个字段、52 组外键、33 条直接指向 echo_agent_content_blob 的外键组、43 个显式索引、48 个自动索引、2 个触发器。
- PRAGMA integrity_check：通过。
- PRAGMA foreign_key_check：通过。
- 合成 Run、历史、定时和 FTS 查询：已记录于 [隔离 SQL 对照记录](validation/probe-results.txt)。
- 上述 SQL 实验只表示隔离 SQLite 行为，不代表实际产品运行验收。

## 本版建议

1. 先修复按会话读取全库和 FTS 旧行清理的查询路径，不先改变格式。
2. 先验证项目 workspace 的 schedule 工具实际可达，再统一工具装配。
3. 正文与收件人一起变化时，验证失败不得把新正文发到旧目标。
4. 内容池先做只读可达性盘点，未知引用阻断回收。
5. 候选新表、通知绑定和 Run 结构必须先在隔离新根试验，不能直接写入现有格式 11。

## 失败和未验证

- 00a 已运行框架与应用定向测试。未将其作为最终功能、性能或外部验收。
- 未创建候选生产表、未修改用户数据库、未发送外部消息。
- 顶层仓库已有 SDK 检出差异，gitlink 为 79fde442，SDK 本地为 aa968a16。应用和框架在取证时均为干净主线。保留原状。

## 可执行性核对

- [离线排期图](parallel/board.html) 在 jsdom 中逐张核对 43 个任务的前置与后继、文件组、接口和跳转。筛选、搜索和重置用例通过。未进行真实桌面布局验收。
- 按 14 批顺序模拟前置交付，43 张卡均可到达。缺依赖、同组双派、跨组写入、目录有读取者、漏接口五项负向用例均被检查器拒绝。
- 00a/00b 已完成。00a 的 Framework 调度 102 项、SQLite facade 1 项、App scheduler 42 项、R4 3 项、tool exposure 8 项加 1 项原有 ignored，日志和退出码位于 `.echo-semantic/local/architecture-work/00a/batch-01`。00b 报告位于 `.echo-semantic/local/architecture-work/00b/batch-01/coordination-report.md`。W01 两次派发分别遇到会话压缩错误和提供方 429，尚无设计交接，产品代码未修改。

## 执行日志

协调者只做排期、冲突消解、交接核对和验收。代码与测试由各责任组维护。记录时间按执行机时区。各卡证据相对主根 .echo-semantic/local/architecture-work/。

### 2026-12-18T17:44:29+08:00

00a、00b 的定向证据及占用报告已核对。之前的压缩错误与 429 未产生交接。W01 新分派只读基线，先确认场景与接口，产品文件尚未开放。

新增核对通过 无。分派 01a data batch-03、01b schedule batch-03、01c delivery batch-01、01d runtime batch-01、01e surface batch-01。

### 2026-12-18T17:52:44.192140+08:00

原子代理投递或压缩失败已记录。W01 由五个项目内执行会话接手同一只读分派单，实际交接以隔离证据为准。

新增核对通过 无。分派 01a D@01a2888f-c5ea-7ea0-8923-4113af9f5c62 batch-03、01b S@01a28890-68ca-7011-92ee-b81a9ae08094 batch-03、01c M@01a28890-6adc-7721-8857-7f8e223a4a8c batch-01、01d R@01a28890-6d27-7500-ac47-5b09dcfb9df4 batch-01、01e U@01a28890-6fc0-7043-b2f4-0bb8c3802256 batch-01。

### 2026-12-18T20:09:56.370554+08:00

01e 已核对前后端入口和正反用例。IPC 命名、读取失败、部分成功和失效建议的双端验证留到 U 的接线窗口。Q 追加合成夹具和基线计量，原结果原样保留。

新增核对通过 01e。分派 无。

### 2026-12-18T20:13:45.063618+08:00

01b 已核对共用请求、回执、状态表和插件边界。Agent 与 Tauri 使用同一 Runner，定义与通知仍走分步写入。先修旧格式的错误投递风险，再收敛应用管理服务。

新增核对通过 01b。分派 无。

### 2026-12-18T20:15:44.280688+08:00

01c、01d 已核对五渠道回执、管理锁和工具注册、资源取得位置。工作区定时工具和写入/模型许可仍缺运行证据。F 对照上游接口与既有消费者。

新增核对通过 01c、01d。分派 02b F@reserved batch-01。

### 2026-12-18T20:15:45.721098+08:00

已登记 02b 执行会话。产品改动按依赖逐项开放。

新增核对通过 无。分派 02b F@01a28914-6657-7513-807c-10af78ef64d4 batch-01。

### 2026-12-18T20:20:26.823211+08:00

已核对 01a 的 12 个枚举种类与 7 个泛型种类，新增发现 native_primary_source 需纳入恢复验证。按 handoffs-w01-approved.json 固定交接版本，E、I 可开始设计。D 结束交接自检后接查询实验。

新增核对通过 01a。分派 02c E@reserved batch-01、02d I@reserved batch-01。

### 2026-12-18T20:20:29.147264+08:00

已登记 02c、02d 执行会话。产品改动按依赖逐项开放。

新增核对通过 无。分派 02c E@01a28918-b76e-74f0-bbc1-3afe2d5a3382 batch-01、02d I@01a28918-b97a-7051-85b8-a36ebfb48715 batch-01。

### 2026-12-18T20:20:40.355550+08:00

W01 五份交接已核对。W02 四路并行，D 测两种查询与键约束，F 核对框架接口，E 核对内容引用和审核，I 核对格式兼容与切换边界。

新增核对通过 无。分派 02a D@01a2888f-c5ea-7ea0-8923-4113af9f5c62 batch-01。

### 2026-12-18T20:24:19.602091+08:00

02d 首次会话因安全系统提示 Potentially unintended activity 中止，仅留接单记录。改用已有 01 交接及仓库设计文档做兼容矩阵和待核项，不打开数据库或运行备份还原。已核对 203 份源码摘要，框架和应用从干净基线创建本地任务分支。

新增核对通过 无。分派 02d I@01a28918-b97a-7051-85b8-a36ebfb48715 batch-02。

### 2026-12-18T20:26:01.109037+08:00

02d 第二次投递未接单即被同一系统中止。基线补测已完成，两轮各 22 个及单独 5000 事件正确性用例通过，应用为 channels。Q 空闲，按 I/Q 分时规则独立复核 02d 证据。已单列 00a 清场出口 101，保留 3.1 GiB 缓存。

新增核对通过 无。分派 02d Q@01a2890e-8944-7b40-be3e-31e93d088e1e batch-03。

### 2026-12-18T20:26:55.388321+08:00

已核对 02b 的框架签名、特性、48 个静态测试入口及物理释放边界。启动 F、R、M 实现与回归用例。03c 追加 infra/llm.rs 独占写入见 .echo-semantic/local/architecture-work/coordination/supplemental-03c.json。D、E、Q 仍用此前固定的设计输入。

新增核对通过 02b。分派 03b F@01a28914-6657-7513-807c-10af78ef64d4 batch-01、03c R@01a28890-6d27-7500-ac47-5b09dcfb9df4 batch-01、03e M@01a28890-6adc-7721-8857-7f8e223a4a8c batch-01。

### 2026-12-18T20:28:44.849515+08:00

02d 设计交接已复核。持久库代次、UI 预期代次和原数据库 ID 不可混用。格式 11 不改物理结构，候选只准隔离新根试验。X1 仍需核验上游接缝、原触发冻结与回退。

新增核对通过 02d。分派 无。

### 2026-12-18T20:31:43.138031+08:00

核对 M 的 03e 申请，weixin_auth.rs 两个实例变更入口确实共用原管理锁。将其纳入 M 单写，仅限 weixin_forget、run_weixin_auth 的 Confirmed 分支和必要回归，无账号操作。

新增核对通过 无。分派 03e M@01a28890-6adc-7721-8857-7f8e223a4a8c batch-01。

### 2026-12-18T20:34:06.969249+08:00

02c 已核对内容引用和审批误读，E 接手 03f。F 的 03b 变更摘要与交接一致，暂停框架写入，将框架定向验证交给 Q，应用继续开发。

新增核对通过 02c。分派 03b F@01a28914-6657-7513-807c-10af78ef64d4 batch-01、03f E@01a28918-b76e-74f0-bbc1-3afe2d5a3382 batch-01。

### 2026-12-18T20:37:13.302855+08:00

02a 设计及四次独立 SQL 对照通过，10 万无关项查询下推仅解码 1 个目标，未视作 Rust 性能。S 根据已交付样例先做 03d。03b 编译在新增计量夹具报 E0596，Cargo 101，调度器 1，未执行用例。原命令已退出，F 仅修复本卡再测。

新增核对通过 02a。分派 03b F@01a28914-6657-7513-807c-10af78ef64d4 batch-02、03d S@01a28890-68ca-7011-92ee-b81a9ae08094 batch-01。

### 2026-12-18T20:38:13.183553+08:00

02a 在投递代码变化后第 5 次合成实验退出 0，D 开始 03a。W03 六路各有唯一写入人。E 临时持有 runtime.rs 中单个投影测试，见 coordination/supplemental-03f.json。Q 已保全框架失败证据，03b 首次批次清场退出 0。

新增核对通过 无。分派 03a D@01a2888f-c5ea-7ea0-8923-4113af9f5c62 batch-01。

### 2026-12-18T20:40:49.061496+08:00

F 修复后文件 SHA 已比对，Q 重跑 w03-02 框架 4 项新测试及 4 项已有回归，冻结框架输入。

新增核对通过 无。分派 03b F@01a28914-6657-7513-807c-10af78ef64d4 batch-02。

### 2026-12-18T20:45:08.270653+08:00

03b 复测编译和 8 项精确测试通过。1k、10k、50k 下更新 447～484 步，删除 238 步。Q 已核对输入摘要并清理本批 target。03d 的 AppState 单方法交由 S。原 U、A 两次安全系统中止均未改产品，桌面调用方单列接线。

新增核对通过 03b。分派 无。

### 2026-12-18T20:49:34.033728+08:00

03e 和 03f 已交代码、测试与静态检查，待 Q 联编。03d AppState 仅 S 单写，终端兼容调用方由已释放框架工作的 F 临时承担，范围见 coordination/supplemental-W03-U-compat.json。

新增核对通过 无。分派 03e M@01a28890-6adc-7721-8857-7f8e223a4a8c batch-01、03f E@01a28918-b76e-74f0-bbc1-3afe2d5a3382 batch-01。

### 2026-12-18T20:51:53.777820+08:00

03a、03e、03f 共 13 个产品文件的交接摘要已复核。等待应用验证，保留未运行。S 已在 occurrence_run_view 接上 D 的两条定位接口。兼容接线由 F 分时承担，前端和 Tauri 的修改独立登记。

新增核对通过 无。分派 03a D@01a2888f-c5ea-7ea0-8923-4113af9f5c62 batch-01。

### 2026-12-18T20:57:01.609364+08:00

已核对桌面接线 11 个文件摘要。暂停前端写入并运行三个 Vitest 文件、类型检查和定向 lint。03c 需临时扩展，M 负责两个框架文件，R 接 chat_resources.rs，边界已分别登记 W03-F-effect 和 W03-R-effect。

新增核对通过 无。分派 无。

### 2026-12-18T20:57:28.792237+08:00

S 的调度变更和 7 条回归已交接，AppState 接入共用服务，03a、03d、03e、03f 等待 Rust 联编。前端单独验证中。

新增核对通过 无。分派 03d S@01a28890-68ca-7011-92ee-b81a9ae08094 batch-01。

### 2026-12-18T20:59:23.684478+08:00

W03-U-check-01 三个 Vitest 文件 42/42 通过，应用前端类型检查与七个文件 ESLint 均退出 0。JS 模拟桥及 jsdom 通过，Tauri 编译和原生行为待验。D 和 S 分别交叉审核其他组代码。

新增核对通过 无。分派 无。

### 2026-12-18T21:05:47.951000+08:00

S 交叉审查报告 W03-review-scope 发现原审核号恢复、预检和查证三处风险。原端交接已冻结留存，E 和前端调用方分别核实并修正，保持不自动执行旧操作。

新增核对通过 无。分派 03f E@01a28918-b76e-74f0-bbc1-3afe2d5a3382 batch-02。

### 2026-12-18T21:08:08.311774+08:00

C12 框架接口与应用签名对齐，冻结框架运行普通与流式工具定向验证 W03-effect-check-01。03f 过期点击和恢复由 E 与 F（兼任 U）并行复核。

新增核对通过 无。分派 无。

### 2026-12-18T21:10:37.919186+08:00

审核 W03-review-scheduler 交接。重连造成的队首延期及微信取消被阻塞两条时序交 M 在应用端复现与修复。框架暂停写入，单独测 C12。

新增核对通过 无。分派 03e M@01a28890-6adc-7721-8857-7f8e223a4a8c batch-02。

### 2026-12-18T21:10:47.958335+08:00

D 核对 W03-review-scope 第 5 项的条件性损坏反例。保持定位与完整枚举语义分开，查询下推约束不变。

新增核对通过 无。分派 03a D@01a2888f-c5ea-7ea0-8923-4113af9f5c62 batch-02。

### 2026-12-18T21:14:22.200463+08:00

C12 框架层 13 项执行与 2 项上下文验证通过、清场完成。应用真实写许可仍需消除按名字过滤的歧义，框架接缝需补传实际工具能力。前端规则已整改，第二轮检查开始。

新增核对通过 无。分派 无。

### 2026-12-18T21:16:21.300495+08:00

前端新增 7 项后复验 49/49，TypeScript、ESLint 通过。E 第二批核心修正待验证。D 的损坏查错扩及取消前预检，精确范围见 W03-D-delete。

新增核对通过 无。分派 03f E@01a28918-b76e-74f0-bbc1-3afe2d5a3382 batch-02。

### 2026-12-18T21:21:12.283551+08:00

C12 框架接口与应用签名对齐，冻结框架运行普通与流式工具定向验证 W03-effect-check-02。03f 过期点击和恢复由 E 与 F（兼任 U）并行复核。

新增核对通过 无。分派 无。

### 2026-12-18T21:25:00.943295+08:00

已核对 D 的删除两次预检、E 的恢复分支以及 U 的前端修订文件摘要。应用定向验证须包含复审新增场景，尚未签收应用卡。

新增核对通过 无。分派 03a D@01a2888f-c5ea-7ea0-8923-4113af9f5c62 batch-02。

### 2026-12-18T21:25:54.138364+08:00

框架 C12 增补实际工具能力后，echo_execution 14 项和 echo_core 2 项均通过，输入摘要及清场出口已核对。首次 15 项不累加。应用层许可及投递待最终联编。

新增核对通过 无。分派 无。

### 2026-12-18T21:27:15.125742+08:00

03e 两条并发反例已有代码修正和 7 项新增测试，4 个修订文件 SHA 已核对。只余 03c 应用层开发，Q 准备新增覆盖及隔离要求。

新增核对通过 无。分派 03e M@01a28890-6adc-7721-8857-7f8e223a4a8c batch-02。

### 2026-12-18T21:41:54.581546+08:00

应用和框架首轮共同输入已冻结。Q 运行 channels,test-utils 应用联编，核对 79 项和 03c 新增项真实命中，保留父进程和回环隔离。

新增核对通过 无。分派 03c R@01a28890-6d27-7500-ac47-5b09dcfb9df4 batch-01。

### 2026-12-18T21:53:13.959164+08:00

首轮 app-w03-01/attempt-001 编译退出 101，调度器 1，5 个错误和 5 个警告都在 R 的两处增补文件。84 项未到达，保留同批 target。仅重新开放 infra/llm.rs、chat_resources.rs。

新增核对通过 无。分派 03c R@01a28890-6d27-7500-ac47-5b09dcfb9df4 batch-02。

### 2026-12-18T22:00:19.975225+08:00

首轮编译诊断对应的两个文件已重核 SHA，开始应用第 002 轮。同批保留 84 个选择器，未授权其他产品改动。

新增核对通过 无。分派 03c R@01a28890-6d27-7500-ac47-5b09dcfb9df4 batch-02。

### 2026-12-18T22:14:15.483154+08:00

第 002 轮联编成功，84 项命中，82 通过。066 重启债务在 EffectStarted 失败后丢失 Claimed，082 取消错误类型不符。调度器退出 1，原证据及验证输入齐全，仅读写各自的故障路径。

新增核对通过 无。分派 03c R@01a28890-6d27-7500-ac47-5b09dcfb9df4 batch-03、03e M@01a28890-6adc-7721-8857-7f8e223a4a8c batch-03。

### 2026-12-18T22:22:35.167604+08:00

取消错误和通知恢复分别由 R、M 修正。应用第 003 轮保留原 84 项，另用同一测试程序验证两项新增故障用例。

新增核对通过 无。分派 03c R@01a28890-6d27-7500-ac47-5b09dcfb9df4 batch-03、03e M@01a28890-6adc-7721-8857-7f8e223a4a8c batch-03。

### 2026-12-18T22:23:50.222689+08:00

第 003 轮应用核心复验和 Tauri 定向核验共享同一冻结输入，分属两个独立输出目录。前次桌面准备会话因安全系统中止，仅有接单记录。只允许本地编译、纯命令测试，禁实际 GUI 和真实服务。

新增核对通过 无。分派 无。

### 2026-12-18T22:35:00.244945+08:00

应用 003 已核对固定 84 项及另 2 项，86 个唯一命中均过。03a、d、e、f 按本卡范围交付。03c 当前是五路许可与单路真实工具分别验证，R 在隔离副本增补五路真实写入回归。Tauri 原目录 check 退出 0，纯命令测试待核。首次隔离 HOME 误触发 Rustup 下载，随后固定本机工具链。

新增核对通过 03a、03d、03e、03f。分派 03c R@01a28890-6d27-7500-ac47-5b09dcfb9df4 batch-04。

### 2026-12-18T22:41:28.300256+08:00

观测到 RustRover 正在主目录核对应用核心，按外部读者登记，不触碰该进程。Tauri 原件和副本 check 均退出 0，副本单测编译中。03c 补丁仍在隔离目录。

新增核对通过 无。分派 无。

### 2026-12-18T22:54:11+08:00

核对通过 16/43，依赖阻塞 26。仅恢复 03c 的独立写入测试副本。原 04 批未应用，05 批复核发现身份、等待顺序和释放后再次进入的缺口，06 批仍待验证。Tauri 验证及 RustRover 外部检查尚在运行。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T22-54-11+08-00。

### 2026-12-18T22:58:34+08:00

核对通过 16/43，依赖阻塞 26。03c 第 06 批副本的启动顺序、原身份和释放后路径未通过预审，07 批单实例只读复核。桌面检查、两项命令测试退出 0，清场 101。IDE 的核对独立计入外部读者。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T22-58-34+08-00。

### 2026-12-18T23:03:04+08:00

核对通过 16/43，依赖阻塞 26。03c 单文件测试修正。桌面两项命令测试完成，IDE 读者已退出，IDE 退出码未知。07 批指出 06 副本三处反例并披露额外只读检索，未应用该补丁。08 批仅在应用 chat_resources.rs 测试区写入，禁止运行验证。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T23-03-04+08-00。

### 2026-12-18T23:17:12+08:00

核对通过 16/43，依赖阻塞 26。08 批单文件新增测试未过预审，存在同名测试重复及错误提前传播。09 批仅核对该文件，禁编译。Tauri 两项纯命令测试已通过，清场 101。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T23-17-12+08-00。

### 2026-12-18T23:19:05+08:00

核对通过 16/43，依赖阻塞 26。09 批已独立确认编译阻断，10 批移交 D，仅改 chat_resources.rs 中 08 批新增测试。其他文件与构建窗口关闭。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T23-19-05+08-00。

### 2026-12-18T23:23:45+08:00

核对通过 16/43，依赖阻塞 26。03c 原源码 41 个文件只有 chat_resources.rs 的测试区有新增。第 10 批交接后停写，第 11 批仅核对验证资格，未签通过。桌面检查及两条命令测试已过。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T23-23-45+08-00。

### 2026-12-18T23:25:23+08:00

核对通过 16/43，依赖阻塞 26。更正上一条。初始快照后共有 4 个文件变化。03c 测试 1 个，另有 W03-U/align-01 的 3 个前端文件，已逐个核对原件和交接摘要。W03-U/align-01 与本会话分开记账，前端 117/117。03c 待单独运行。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T23-25-23+08-00。

### 2026-12-18T23:25:53+08:00

核对通过 16/43，依赖阻塞 26。03c 单文件只读复核通过。独立第 12 批运行原 86 个用例和新增物理写入测试，不复用旧 target。X1 仍按依赖等待。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T23-25-53+08-00。

### 2026-12-18T23:45:59+08:00

核对通过 17/43，依赖阻塞 25。W03 六卡定向验收完成。03c 第 12 批锁定原 86 项并增加真实写入，87/87 通过；首次配置失败、工具链警告保留，清场 0。X1 首次单仓复核中。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T23-45-59+08-00。

### 2026-12-18T23:53:03+08:00

核对通过 18/43，依赖阻塞 19。W03 与 X1 已完成定向交接，18/43。六张后继卡满足前置条件，其余 19 张受依赖阻塞。建议下一张只读复核 04a，不批量恢复。

本轮清单验证、上次清单和进度快照保存在 .echo-semantic/local/architecture-work/coordination/recovery-audit/board-2026-12-18T23-53-03+08-00。

### 2026-12-18T23:54:27+08:00

按[恢复台账](parallel/recovery.md)签收 18 张。03c 第 12 批 87/87，前端对齐 117/117，桌面纯命令 2/2。基线、源审核和程序运行分别判定。只建议下一个 04a 的单目录范围，未开放并行开发。

### 2026-12-18T23:57:00.321453+08:00

04a 第 01 批 只读。核对 Run 更新涉及的写入、查询、恢复和 1000 次精确去重边界。 见 .echo-semantic/local/architecture-work/04a/batch-01。

### 2026-12-18T23:59:18.235170+08:00

04a 第 02 批 只读。定位摘要查询的实际调用方和可复用的长 Run 测试入口。 见 .echo-semantic/local/architecture-work/04a/batch-02。

### 2026-12-19T00:01:41.866423+08:00

04a 第 03 批 只读。补核去重集合的权威来源、摘要接口调用和事件恢复约束。 见 .echo-semantic/local/architecture-work/04a/batch-03。

### 2026-12-19T00:04:32.177305+08:00

04a 第 04 批 写入。按格式 11 建立可借用的残余视图、校验与按需快照，实现读写分离的上游接口。 见 .echo-semantic/local/architecture-work/04a/batch-04。

### 2026-12-19T00:10:49.107583+08:00

04a 第 05 批 写入。在现有事务上接入借用编码，减少重复读、克隆和不必要写入，补长 Run 正确性与计量夹具。 见 .echo-semantic/local/architecture-work/04a/batch-05。

### 2026-12-19T00:23:11.822407+08:00

04a 第 06 批 只读。核对 Run 列表、摘要、按需详情和恢复调用。 见 .echo-semantic/local/architecture-work/04a/batch-06。

### 2026-12-19T00:25:21.381062+08:00

04a 第 07 批 写入。将调度定位和中断恢复候选切换为四字段 Run 摘要，保留详情公开契约及删除边界。 见 .echo-semantic/local/architecture-work/04a/batch-07。

### 2026-12-19T12:31:30+08:00

04a 第 08 批（D，主实例续接 batch-07 接口）：实现 RunSummary 四字段投影、query_run_summaries 默认 None 与 SQL 覆写、FileTaskStore 两条摘要查询、occurrence_candidates 与 recover_incomplete 接线。独立 target 离线编译 15m15s 退出 0；核心 6/6，扩大回归 121/121（一项 stdout 被子进程输出穿插，exit 0 且 test result ok）。1000 次长 Run：run_updates 1000、full_run_updates 0、record_updates 2000、event_inserts 1000、receipt_inserts 1000、blob_delta 4000、blob_byte_delta 7538860；apply_ns 1656338625、reopen_ns 5003625（单次采样，非性能结论）。

新增核对通过 04a。分派 05a F@f-05a batch-02、05c M@m-05c batch-02、06a R@r-06a batch-01、06b I@i-06b batch-02、08a E@e-08a batch-02；04b 已就绪待排期。

### 2026-12-19T14:20:00+08:00

W05 联合验证通过并验收：05a batch-03（框架 609 sqlite / 577 default / integration 525 / contract 3+3+2=1719 通过）、05c batch-02、06a batch-01（+batch-02 测试修复）、06b batch-02、08a batch-02；04b batch-02 同轮验收（新 6 项在 lead 修正 fixture schema 顺序后通过）。app-core 新 26 项 + 39 项指定回归 + 模块分组（evolution 103、extension_control 34、channel_runtime::management 73、weixin_delivery 19、weixin_cron 6、agent_pool 85、state::workspace_transition 34、workspace::runtime 19/1 ignored、runtime::tests 244/3 ignored、infra 20、register 3）与 04a broad 121 全部 exit 0。06a 三域实测：chat 14914 B / 3728 tokens、task-run 14228 B / 3557 tokens（限 16000/4000）。

故障与修复：05a 缺 parse_timezone 包装（lead 补）；06a 测试 async 标注（r-06a batch-02）；weixin_cron OriginalOwners 的 Weak<ChannelRuntime> 触发 Send 递归溢出 E0275（lead 在 lib.rs 加 recursion_limit=256）；05a 框架侧 3+4+17+2+2 个编译/测试错误（batch-03 修，含 cron 0.12.1 七段 year 的 month_lower_bound 缺陷改为 instant−1s 精确回验）；04b 新测试 fixture 先建 tool_execution 导致 run 组件缺失（lead 调整顺序后 6/6）。

新增核对通过 04a、04b、05a、05c、06a、06b、08a（25/43）。未跑：feature matrix check、demo、all-features、V03/V04/V05/V10/V12 整矩阵与性能。04c、05b、06c、08b、08c 就绪待派发。

### 2026-12-19T16:20:00+08:00

W06 联合验证通过并验收：04c batch-03、05b batch-03、06c batch-03、08b batch-04、08c batch-03。app-core 第 01 轮编译 9 errors → 四 owner 修复（05b 4、06c 3、04c 1、08b 1）→ build2 exit 0（15m41s）→ build3 exit 0；29 项新选择器中 28/29，唯一失败 scan_is_read_only 换 SELECT total_changes() 后通过；state service_bootstrap 的 scheduler_init_failure 测试因 05b 忽略旧 backend 改以损坏 schedule schema 注入失败后通过。W06 组回归全过（scheduler tools 16/management 5/runner 19、channel_runtime 97+19+6+3+1+29、chat_driver 51、chat_resources 19、delegation_scope 4、executor 24、execution_scope 12）；跨波 w06 组回归全过（agent_pool 85、tool_assembly 9、workspace_transition 34、runtime 244/3 ignored、workspace::runtime 19/1 ignored、evolution 103、extension_control 34、agent_invocation_store 21、restore_validation 3、infra 20、ordinary 2+1+5、channel mgmt 19）。echo_state content_inventory 12/14 → 修 2 测试（total_references 6、raw 连接 foreign_keys=OFF）→ 14/14；content 16、backup 6、schema 10、db 30 通过。I 侧 05b snippet 已应用（start_scheduler_with_store SQLite definitions + BindingAdmissionHost；state/tests 适配）；06b/06c 的 capture_scope 消费进入真实 channel 路径。

新增核对通过 04c、05b、06c、08b、08c（30/43）。未跑：feature matrix、all-features、demo、V03～V13 整矩阵与性能、e2e GUI/Tauri。W07 就绪：04d(Q)、05d(U)、05e(D)、07a(R)。

### 2026-12-19T18:10:00+08:00

W07 联合验证通过并验收：04d batch-04、05d batch-02、05e batch-04、07a batch-03（另 05b batch-04/05、06c batch-04 为 05d 支持与 cfg 修复）。app-core 编译：build1 3 errors → 修 → build2/build3 exit 0；新 15 选择器 15/15 通过。04d 新增 architecture_contracts(6)/architecture_queries(4)/stream_storage E1–E3(3) 共 13 项：首跑 9/13 → 测试假设修正（record_call Accepted duplicate Err+回读、E1 轮询时序、E2 脚本）→ 12/13 → C5 改为显式 recover_interrupted_calls → 13/13。Tauri gui check exit 0（3m31s）；tauri::commands::scheduler 7 项 lib 测试通过；前端 vitest 定向 95 通过，tsc/eslint/prettier/npm build exit 0（全量 vitest 4 项既有/环境失败）；06c cfg 修复让 gui 无 test 构建通过。回归：weixin_delivery 21、scheduler runner 20、service_tests 7、tools 16、management 5、chat_driver 54、tasks::service 4、run_driver 6、executor 24、execution_scope 12、business_tables 42、restore_validation 4、agent_invocation_store 21 全过。

新增核对通过 04d、05d、05e、07a（34/43）。未跑：V03～V14 整矩阵、全量 vitest、feature matrix、性能。W08 就绪：07b、07c、07d、08d。

### 2026-12-19T18:55:00+08:00

W08 联合验证通过并验收：07b batch-05、07c batch-04、07d batch-02、08d batch-03。app-core build1 17 errors（07c 新测试放在 pre_effect 模块看不到 tests 私有 helper）→ 移动 → build2 exit 0 → 首跑 16/22 → 修 6（07c 夹具 final answer、07b read_generation/coverage 语义、08d 4 个夹具断言）→ 加 replay tail 守卫/新测试 → 22/23 → 07b 末项 fresh scope turn PK → 23/23。组回归：chat_event_log 202、transcript 9、tool_execution 43、application_backup 27/1 ignored、sqlite 7、restore_validation 4、executor 25、chat_resources 20 全过。Tauri gui check exit 0（172s）、tauri::commands::panels 30 项通过；07d 前端 vitest 54 定向 + 310 回归 + 36 endpoints、tsc/eslint/prettier/build 通过（全量 vitest 同 4 个既有环境失败）。

新增核对通过 07b、07c、07d、08d（38/43）。仅 06d 就绪（组合根切换）。X2、09a、09b、09c 待 06d。

### 2026-12-19T19:45:00+08:00

06d 通过并验收：batch-02 写 8 文件（runtime.rs、state/app_state.rs、workspace_service.rs、composition.rs、mod.rs、tests.rs、新增 shutdown.rs / agent_control.rs），batch-03 修 shutdown.rs 的 Agent trait import。app-core build1 1 error → build2 exit 0；3 新选择器 3/3。回归：runtime 245、state 161、scheduler 59、workspace::runtime 19、agent_pool 85、tool_assembly 9、tasks::task_runtime 433 全过。Tauri gui check 0（150s）、tauri::commands 203 passed / 5 ignored。启动门序：install scheduler/control/channel → cron_runtime.bind；fail-closed receipt；删旧 backend/open_scheduler_store；shutdown/agent_control 模块拆出。

新增核对通过 06d（39/43）。仅 X2 就绪（合并前接口联调和移交）。

### 2026-12-19T20:05:00+08:00

X2 完成并验收：发布 09a 不可变输入冻结 R01-X2-1（validation/x2-inputs.md + .json）：149 文件（107 tracked M + 42 untracked，9,201,518 B）SHA 校验 149/149、verify.py exit 0（1262 链接）。C01–C12：6 条定向闭合（C02/C03/C04/C05/C11/C12），6 条具名缺口（C01/C06/C07/C08/C09/C10），未签任何 V 场景。G01–G16 已列：G01 C09 evidence TOCTOU；G02 C06 绑定同事务；G03 C01 capture_scope 仅 Channel；G04 C07 平台级回执缺口；G05 C10 清理未跑；G13 官网未镜像；G14–16 矩阵未跑。109 个按名新选择器 + 各组回归只作定向证据。

新增核对通过 X2（40/43）。仅 09a 就绪（固定版本统一功能验收）。

### 2026-12-19T20:34:35+08:00

恢复当前 active goal，未另建重复 goal。核对顶层与框架/应用 HEAD 未变化，SDK 既有检出差异未修改。W10 同源首轮原始退出保存在 `coordination/w10-check-01`，包括框架渠道 525、SQLite 状态 592 与应用分组回归。它们不覆盖后继源码。

09a 修复阶段已补 durable journal generation 的回放/前端游标隔离，以及全部已加载工作区工具安装失败和 schema 超预算的启动门。前端定向 135/135 通过，Rust 尚在编译，未签统一验收。原输入 R01-X2-1 原件保留，修复输入 3800 文件另冻结于 `.echo-semantic/local/architecture-work/09a/remediation-01/inputs.json`。本阶段所有源码由 root 独写，子实例停止写入与新构建。

剩余实际工作包括审核 witness 下传到事务边界、平台回执消费、框架 visitor 与应用盘点接线、隔离副本清理验证，以及统一验收、原规模串行性能、官网镜像和后继可校验备份。C06 保留格式 11 的复合更新安全拒绝分支，不能声明已实现同库绑定表。当前没有提交、推送、合并、发布、旧用户数据操作或真实渠道发送。

### 2026-12-19T21:06:00+08:00

09a 统一功能验收 **interim 未通过（未签）**。20:01–20:17 在 R01-X2-1（149 文件）下完成 49 项检查：47 exit 0，另 verify-root 1 预期、verify-board 1 已修（writePaths 移除 x2-inputs.md，verify-board-final 0）。关键通过：orch --all-features scheduler 127、app-contracts 101/1 ignored、r4 3/3、tauri gui check 0、docs-parity 0、fresh_root_production_assembly 1/1（5.93s）、5000 native events 1/1、feature matrix 11 项 0、18 组回归全 0。

随后主根发生外部并行改动（非本会话 subagent；.echo-semantic/.../09c/docs-prep-01 20:19 文档 13 文件；09a/remediation-01/02/03 20:24 起改 chat_event_log/chat_preview/tool_assembly/types/chat hooks 等）。R01-X2-1 因 V01 失效；重冻 R01-X2-2（173 文件，20:42，shasum 173/173 OK）。在 X2-2 上 chat_event_log:: 定向验收 **exit 101：165 passed / 37 failed / 2 ignored**（32 native source digest、4 hitl_current 缺 journal_generation、1 session），外部 remediation 自己的运行同为 165/37/2。20:43–21:05 外部仍在改并编译（remediation-03，check.exit=0），未建 R01-X2-3。09a 结论为「未通过/未签」，V01–V14、V16 均为部分，V15 未验；下一轮需等外部停写→重冻 R01-X2-3→重跑 chat_event_log 及受影响组→再判。

09a 证据：validation/09a-acceptance.md/json、validation/results.md、coordination/w10-check-01/README.md、x2-inputs.md §12。产品源码未由本会话 09a 修改；未 git。

### 2026-12-19 后继修复与验证

详细范围见 [统一验收中的后继修复](validation/remediation.md)。remediation-01 编译 0，工具 11 通过，聊天 165 通过 / 37 失败 / 2 ignored，原失败保留。代次字段进入原生摘要导致失败，现已改为仅在传输包装携带。remediation-02 编译因测试 FunctionSpec 导出路径错误退出 101，后继修复。remediation-03 全测试目标类型检查 0，remediation-04 新 Skill prepare 接缝与消费者再次类型检查 0。最终二进制正在 remediation-05 编译，未签测试通过。

前端四组 274 项及 tsc 通过，官网来源同步器 25 项通过。显式工作树候选模式将当前未提交源码与干净 Git 来源区分，已经同步 ADR 0123～0125 和两篇框架中文文档。完整官网检查的格式、lint、脚本、来源、单测与 build 通过后，E2E 因浏览器缺失 16 失败，下载恢复多次超时仍在进行。新增 ADR 0126 与应用 ADR 更新后需重新同步和核验。没有推送或 Git 写操作。

### 2026-12-19T21:24 后继回归

remediation-05 编译 0。串行实测工具装配 12、chat_event_log 202（2 ignored）、evolution 104、内容盘点 17、通知映射 8、应用备份 27（1 ignored）、任务上下文 32 全过。聊天原 37 项失败全部转绿。channel-lifecycle 旧模块选择器 0 命中无效，正确选择器 5 通过 / 1 失败，未实现 recorded-send 的测试插件应为框架保证的 NotSent，已修断言。infra 45 通过 / 3 失败，定位为预算闸门错误覆盖无 TaskRuntime 的独立工厂，已把最终请求预算收回应用真实注册 Run 的入口。该修复待重新运行，未签通过。

前端全量 lint 和 prettier 0，vitest 1680 通过 / 2 失败 / 4 skipped，另有 3 个 suite 因缺当前 wire fixture 未收集。两项失败是旧录制源码摘要不一致，未修改断言。原采集脚本现以 Python 3.9 兼容的流式 SHA 实现运行，当前在 `.echo-semantic/local/frontend-wire-d0cs6577` 串行构建 all-features 原生产者，准备重录再跑前端。没有以手写 JSON 替代当前 Rust 录制。

R02 计划备份已生成 57 文件，解压摘要 57/57，verify/probe 0。该包为进行中切点，后续变化另备份，不重签 R01 或 R02。

### 2026-12-19T22:20 统一回归进展

wire-03 当前源采集 0，source_drift=[]，生产者和完整源码摘要均已保留。注入当前 frontend.env 后 npm test 0，1704 passed / 4 skipped，149 suites passed / 1 skipped；前端 build 0。应用 core 全量串行自然退出 101，2638 passed / 3 failed / 10 ignored。一个渠道 fixture 未实现 recorded send，原测试错误期待发送成功，已修为 NotSent/false。两个普通后台控制失败继续按真实路径查因，receipt 断言补完整结果；首轮工具发现后 schema 已暴露预算压力，已显式延迟目录、diff 与记忆检索初始 schema，保留原工具目录和 tool_search 可达性，不增预算、不删除能力。wire-04 正在重建，未签后继通过。

原规模性能尚未开始，不把 core 全量中局部压力场景当成 09b。官网浏览器主体已下载并保留，headless 组件下载中，原 E2E 缺浏览器失败仍保留。

### 2026-12-19T22:31 动态工具预算回归

wire-04 捕获 0，frontend 全量再次 1704 passed / 4 skipped。原渠道单项回归 1/1。两个后台控制仍分别在 16601 B/4051 token 和 17009 B/4153 token 被正确预算闸门拒绝。完整 receipt 已留证，没有调整预算或移除控制能力。进一步把较低频 command cell 枚举/订阅 schema 放到现有 tool_search，保留 wait 与 stop_cell 首轮可见，全部工具仍注册。策略快照按实际分组更新，并新增保留发现目录测试，使用精确选中集合计数替代过期首屏数量假设。wire-05 正在串行构建，尚未宣称消除失败。

首轮删除内置 web_search、GUI 简化和调度六工具的已有卡沿用原源码与证据复核，当前重验覆盖动态发现、实际调度与通知链的更大范围。无旧用户数据操作、真实外发或 Git 写入。

### 2026-12-20T01:04 静态收尾

应用 core 全量 2642 passed / 10 ignored、Tauri 224 passed / 5 ignored、框架所选 sqlite/channels 配置全库 1183 passed / 2 ignored、架构契约/查询/门面 6+4+3、新根装配 1、当前 wire 与前端全量 1704 passed / 4 skipped，均已有原始出口。原规模 1k/10k/100k 与 5292436 字节性能通过，100k 合成准备约 1273s；HTTP 5000 生产者事件压力 1.85s 通过，首/后继结算约 0.876/0.617s，真实本地 send_requests=3，不能表述为 5000 条平台发送。

严格 Clippy 首轮失败已修，不弱化 -D warnings。移除死门面与未用 usage 修剪函数，测试专用构造器按 cfg(test) 编译，清理导入与等价写法，修正已有公开发送 trait 返回类型的可见性。中间产生的孤立注释和测试变量初始化错误均保留失败与后继修复。static-04 工作区 all-targets/all-features Clippy 0，严格 lint 与最终同源复验继续。最终 source 输入另存 final-source/inputs.json，旧功能与性能不自动续签后继摘要。

## 2026-12-21 继续 09a

暂停前录制的生产者自然退出，3,801 项输入复核一致。当前目标延续 R01，基于实际工作树继续。先前的 09a、09b 已在旧输入各取得一次完整本地运行，仍保留为历史对照，不能签给后继修复后的候选。原始日志在主根 `.echo-semantic/local/architecture-work/` 下。

- `09a/resume-01` 的渠道库 526、状态库 SQLite 592、最小框架 1080、框架带 sqlite/channels/subagent 1473、调度器 128、文件隔离 3，以及消费者 2+3+3 已通过。原特性编译失败和语言描述断言失败均保留。框架测试各有 2 项显式忽略。前端重放定向 157 项通过。
- `09a/resume-02` 生产者录制无来源漂移，工具、审核、Run 查询、通知首批 8 项通过。三域真实目录内普通及任务首轮均有 20 项，分别为 10185 和 10877 字节。实际七种延迟能力逐个通过注册的 tool_search 激活。大集合仍受模型请求预算限制。
- 后继提交结果未知的分类、候选按 ID 回读、列表分页和审查回执查看要在新切点统一复验。仅运行隔离 SQLite、模拟模型、回环服务及本地站点。未操作既有数据、设备与账号，SDK pin 及各仓提交保持原样。

## 2026-12-21 R03 交付

- 09a 对同名工作区、确认丢失的编辑、候选分页、回执查询、错代次和真实录制补验。最新应用核心 2648、Tauri 224、前端 1710。实录断言最初把整页代次误作持久事件字段，修正后按原完整消息、流与代次核对。前序 `resume-03`、`resume-04` 及首次前端失败保持独立。
- 09b 静默运行两轮 1k、10k、100k，固定 5292436 字节，保留 306 个样本与原 5000 事件的两轮本机 HTTP 结果，不把夹具复制变化当成产品提速。
- 09c 站点工作树候选核对、原始来源、测试选择器、文档、ADR 及示例见 [交付](validation/delivery.md)。R03 归档外层哈希及还原结果留在同机独立目录。原有子仓 HEAD、暂存和 SDK pin 未调整，未提交或推送。
