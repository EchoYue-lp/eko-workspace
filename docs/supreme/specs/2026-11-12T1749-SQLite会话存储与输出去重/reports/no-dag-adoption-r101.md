# r101：采用主 Agent 自主执行与应用 DAG 退役方向

记录日期：2026-11-16。当前为**功能开发**，本报告记录本次文档接续，不宣称应用已退出图或新schema、完整功能、备份、性能已通过。

## 当前执行来源

用户已在主会话明确裁决“采用磁盘新方向：退出 Echo 应用 DAG”。主会话继续原 SQLite Goal，采用最新 [Design](../design.md)、[Goal](../goal.md)、[续接入口](../continuation-prompt.md) 和 [第三章](../chapters/03-主Agent执行与应用DAG退役.md)。Framework 的独立可选 DAG 保留；应用不再保留显式或隐藏图模式，不另建替代工作流引擎。

活动计划为原 [04 驱动](../plans/plan_04_数据库驱动统一与依赖修复.md)、[05 数据库工具](../plans/plan_05_Agent数据库开发与操作.md)、[07 Framework存储合同](../plans/plan_07_框架业务存储契约与SQLite基础.md)、[09 主Agent自主执行与应用DAG退役](../plans/plan_09_主Agent自主执行与应用DAG退役.md)、[06 最终验收](../plans/plan_06_新数据根完整验收与性能验证.md)。五者保持磁盘当前身份/Outcome与ready；原08保原身份/Outcome并abandoned，不恢复为ready，也不冒作完成。开发依赖以原 [delivery-map](../plans/delivery-map.md) 为准，不表示产品仍使用DAG。

## 原成果保全与本次同步

原r96“普通协作加可选应用图”成果及失败保原切点。r04官方绑定、r05发现并行方向后的停点、已写ADR/源/程序与实际类型/定向结果均未回滚或追改；r96报告已标为历史并指向本报告。本次方向修订不让旧程序/旧profile或图测试续签无图应用资格。

本次文档同步范围如下：

| 载体 | 当前处理 |
| --- | --- |
| 主根/Framework/CLI AGENTS | 最新应用无图裁决置顶；旧三层块明确历史；当前术语、能力与单一权威规则同步，历史授权和精确风险原文保持 |
| Framework ADR0114及中文调用/任务说明 | 调用scope、独立窗口投影、监督槽和原生命周期按中立能力说明；DAG/claim/CurrentAgent节点只面向独立可选图消费者，不要求Echo使用 |
| 应用ADR0070/新ADR0071 | 原显式执行者ADR保历史；新ADR记录退出图的取舍、保留运行/目标验收、领域要求与未取得资格 |
| 应用架构/持久化/运行说明 | 当前入口改为主Agent、Todo、普通session/invocation和Goal；原图适配/文件权威材料标历史，schema仍在实现，不以旧表数签新目标 |
| 官网中文overview/capabilities/storage源 | 去掉应用仍可选择显式图的承诺，保普通调用/目标验收和Framework独立图边界；没有重建或手改public生成物 |

前像、逐文件源摘要、差异及官方回执位于主根 `.echo-semantic/local/sqlite-goal-20261113-r01/finalization-r01/no-dag-adoption-r101/docs/`。本writer不改业务代码、Design/Goal已确认语义或表章节，不运行产品Cargo/Node/GUI测试，不改SDK pin或Git交付状态。

## 当前权威与实施边界

主模型维护工作方案/Todo，自己执行或按需委派，一项Todo可多调用，同子会话可继续。GUI/IM/cron沿原接纳、轻量TaskRun、AgentTurnDriver和SQLite owner，保角色/Agent/session与execution独立身份、消息/HITL、取消暂停、配额、真实物理EOF及UNKNOWN监督。

应用图工具、默认内存图旁路、节点/依赖/claim、图IPC/HTTP/UI/提示词与按图恢复属于退役范围；Run/Goal、要求/证据、普通Todo/session/call、实际工具尝试、producer/输入/occurrence/delivery认领、实体CAS与内容/来源不随名称删除。已写投影、监督槽、HITL/消息及lease修复按真实非图用途复核保留。

requires_plan仅要求方案正文时沿原批准/目标修订，确需可执行DAG时在激活/调用前明确不支持。目标完成仍核原用户要求、目标修订、实际结果/产物来源、必要observed和已要求review；Todo completed、调用outcome、Turn结束、工具success与投递送达互不替代。辅助失败保真，但不把全部历史调用必须成功作为通用门槛。

存储复用原数据库/task_run/task_record/operation/content池；应用图表/列退出后的准确schema、组件shape/格式拒绝、FK/SHA/CAS和备份检查由存储writer收敛后再官方同步。当前旧格式8/57表等只保原切点，不宣称新目标实建或兼容迁移。已有用户数据不读取/采用/ALTER/DROP或清理。

## 文档校验与资格

本次只读运行官方delivery-map/plan artifact validate：map及活动04/05/07/09/06均自然0，输入前后摘要无漂移；08的abandoned与其它活动ready逐值核对。本次未调用revise或lifecycle，未重置侧会话修订。原命令、原stdout/stderr/出口和source snapshot见 `docs/official-validation-r01/execution.json`。该结果只签这一文档切点；存储章节后继变化需另存官方刷新/验证，不覆盖本次原件。

Framework r98原类型/no-run及registration18、projection2、close生命周期4的通过保原窄源正确性；AppCore r100自然101及后继类型修复也保原切点，不能签本次无图应用类型或功能通过。源码退役、真实普通委派/同session冷恢复/消息/HITL/取消、目标成功/失败/证据不足及验证器异常、三入口原scope、实际Rust JSON到前端等仍须由最终源码取得结果。

继续功能开发→固定源码统一功能（含新根无JSONL/无应用图schema、事务、备份、外部清单、源路径不可用的独立进程恢复和坏备份拒绝）→安静性能。原图载体保全后逐项映射：图语义转Framework独立消费者，Echo真实无图载体保同规模/负载、模型工具次数、HTTP/HITL/only-once、来源/SHA/FK/opaque/raw-approved及15/10/20秒预算，不加skip/ignore、不弱化阈值、不声称旧原命令0。原1k/10k/100k、5,292,436B及5000混合压力另取当前同源结果。

人工GUI、真实Provider、手机、SDKHost、精确mainCI和Git交付未由本次文档取得；所有可独立工作完成后按最终精确source/lock提交必要风险材料，不扩大旧授权。
