# 新对话提示词：继续原 Echo SQLite Goal（2026-11-17个人桌面轻量设计）

继续原Echo SQLite Goal。本次是原Goal的范围和验收修订，不创建替代Goal，不按旧计划编号从头重做。用户已经确认采用个人桌面助理的轻量方案，并明确要求将原Design、Goal和活动计划原位更新。

2026-11-27 用户明确收窄本地安全验收。项目自有代码、依赖接线和项目自行维护的补丁继续按实际边界审查并修复已确认缺陷。第三方漏洞修复、专为告警的依赖升级及精确风险复签退出当前 Goal 的本地完成条件。已运行的扫描、失败与候选记录在原切点保留。正式发布资格按对应规则独立处理。

## 2026-12-14 当前任务

执行 [轻量化会话存储 Goal](goal.md) 和 [按模型调用保存会话](design.md#按模型调用保存会话)。每次输入保存一次，每次模型调用合并文本，每个思考块单独保留，每个实际工具调用及其结果各保存一次。普通流式增量只留在活跃执行的内存，恢复只读必要阶段快照和已提交的结果。本次取代普通传输分片必须永久保存和逐条重放的旧要求，保留模型协议要求的真实内容和权限边界。

沿原 plan_07、plan_09、plan_06 推进。先用相同输出、不同切分建立对照，再接通完整消息、历史和渠道，最后退出逐片写入并复测。先前的 IM 显示修复及历史首屏优化保留，不能当成持久化已达标。旧库不自动迁移、清理或回填。

## 先完整读取的唯一来源

工作根：/Users/ls/MyWork/code/ylp_agent_learn/lp-agent。

1. docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/continuation-prompt.md（本文件）。
2. 同目录design.md、goal.md、chapters/01-数据库表设计.md、chapters/02-Agent数据库开发与操作.md、chapters/03-主Agent执行与应用DAG退役.md。
3. plans/delivery-map.md及以下5份精确活动计划：
   - plans/plan_04_数据库驱动统一与依赖修复.md
   - plans/plan_05_Agent数据库开发与操作.md
   - plans/plan_07_框架业务存储契约与SQLite基础.md
   - plans/plan_09_主Agent自主执行与应用DAG退役.md
   - plans/plan_06_新数据根完整验收与性能验证.md
4. 当前主根/子仓AGENTS、实际源码、写权、freeze、在途命令与真实receipt。发生新代码/逻辑/设计冲突先给具体证据和建议、及时找用户确认；已批准的本方向不再重复询问。

## 已确认的新目标，取代旧严格协议要求

- Echo应用无通用DAG，以主Agent、普通Todo和按需委派为核心；Framework独立可选DAG、合理File/InMemory/SQLite公共能力保留。
- 原共享运行时和AgentTurnDriver不另建；原工作区/会话/数据库/工作目录、工具、模型、权限/HITL及生命周期在接纳处捕获一次并显式传给真正模型任务。不读guard服务、不从当前GUI焦点/全局注册/Pool弱引用重找owner。
- Run/ToolCall结果和状态由原执行路径直接保存。事件总线、UI、Trace只通知/查询，不要求异步结果消费者存在才能结束；不要继续扩“消费者就绪证明＋Goal来源pin”补这类耦合。
- 保普通SQLite短事务、必要FK/唯一键、内容去重、有界分页、原始/批准/opaque/native/参数与大整数保真。同session互斥、错目标/迟到隔离、取消后物理收尾保留。
- 只在重复发送、IM message ID、cron触发、HITL回复等实际入口保稳定ID/简单去重。取消普遍operation digest/replay receipt/全效果exactly-once和跨库/文件/网络事务协议；不是批量删除所有CAS/hash/claim。
- Goal完成由主Agent根据真实结果判断；用户要求的测试/review应实际执行、保真实退出码和结论。取消普通Goal completion gate、GoalToolStart/Source、Review input/result/head封存及产物来源pin硬门槛。接受模型可能误判，不伪造通过、抹失败或把未知写入当没执行。
- 重启恢复消息/Todo/结果与必要窗口；没有实际owner的旧活动运行标中断，以新Run继续，不精确复活旧调用，不自动重发效果未知的写入。活进程后台/消息/暂停/取消仍需正常监督。
- 主子各有原HITL请求归属，统一GUI/IM呈现；业务澄清由主模型协调，用户回复只作用于原有效request，不重复配对/批准/结算，无人值守不自动批准或借当前GUI。
- 默认备份SQLite一致快照＋应用管理文件＋简单清单。外部项目/用户数据库/远程环境列外部依赖；原路径不可用时独立恢复包内应用数据，不要求恢复完整项目环境或重证历史Goal；坏包/坏库拒绝，恢复不重执行。

## 接续与实施方式

先核当前安全停点；在途构建/验证自然结束，保source/program/log/真实出口，实际依赖reader0后按单文件单writer写。保全部既有WIP和失败，特别是已完成的SQLite去重/分页、原上下文跨任务、普通委派/session、HITL/物理收尾接线；不盲回滚，也不把仍按旧合同开发的源码冒作新设计已实现。

先给一份简明“复用/收缩/退出/仍需修”的实际源码映射，然后实施。优先把真实结果保存收回执行路径，再收缩Goal证明和精确恢复；必要最小DDL先同步表章节/字段。旧严格测试原件保留并逐条记仍成立/需求取消或替代/Framework独立合同；退出不等修绿，不批量skip/ignore，不削弱仍成立的权限、数据、必要去重或预算断言。

保原聊天、长目标、消息/控制、工具/附件、preview/批准/历史/发送就绪、Trace、投递、cron、演进、Fork/Side、删除、三引擎数据库工具和Echo身份。无内部JSONL或旧数据/历史重放兜底。所有可独立工作继续推进，不停在状态总结。

全部必要功能与定向正确性完成后，固定source/features/profile/program统一完整前后端功能、静态、feature、公开示例、构建、Review及新备份/中断接续。之后安静运行原1k/10k/100k、5,292,436B、5000真实HTTP混压与15/10/20秒预算；准备、分项、总时和DB/索引/WAL/SHM/文件空间齐全，独立5000正确性不代计时。旧source/profile不续签。

## 当前材料与边界

本侧只完成文档/计划修订与官方结构校验，未实施新产品合同。前像、授权和校验原件在 .echo-semantic/local/sqlite-goal-20261113-r01/desktop-simplification-20261117-sidechat-r01/，变更说明见reports/desktop-simplification-20261117.md。原r124“34P36F1原I”等失败仅保其source切点；后续主会话可能已继续开发，必须读最新CURRENT/源码/receipt，不重启旧handle，不拿旧数字作当前资格。

本次未改AGENTS或长期子仓说明；实施者按实际安全写窗同步与本设计相关的规则/中文ADR/示例。用户最新明确设计修订覆盖本主题旧的严格证明/精确续跑/外部项目完整恢复要求，不扩大其它权限。活动5计划保原身份/高层Outcome/依赖/ready；原01/02/03/08保持历史abandoned，不新增替代Goal或计划。

2026-11-26 用户授权在各所属仓的非 `main` 任务分支保存对应的本地里程碑。可按真实验证状态提交 WIP，使用 `git -c commit.gpgsign=false commit`，记录 SHA、范围和验证结果。旧用户数据采用、自动 GUI、SDK pin、推送、合并、发布和更新 `main` 继续按原授权执行。最终按实际实现、当前源功能与性能、项目自有代码安全审查和未完成事项报告。人工 GUI、Provider、手机、SDK Host、三语、精确 main CI 与 Git 交付各有独立资格。
