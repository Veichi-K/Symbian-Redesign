# Roadmap / 路线图

1. Curate historical toolchain, bootstrap, file-service and UI research into reproducible public evidence where rights permit.
2. Audit standalone host tools and source provenance; publish independently usable components with tests.
3. Track NeoSymbian and its upstream locks; isolate upstream-based adaptations from independent ARM32 history.
4. Verify modern kernel and existing Symbian userland ABI, processes, asynchronous IPC, file services, persistence and core graphics with real guest execution.
5. Integrate modern host/device interfaces and representative software compatibility; OEM GUI customization follows a mature core.

These are goals, not claims of working features. Releases should state exact scope, inputs, verification, limitations and license. / 以上为研究目标，不等于完成；正式成果逐项核实再公布。

## 复核后的重点 / Priorities after the 2026-12-22 review

1. 在已验证的 BAFL 只读路径上检查绝对资源 ID 与语言回退。 / Extend the verified BAFL read path to absolute resource IDs and language fallback.
2. 定位 CenRep、AppArc 启动时最早的只读拒绝。 / Trace the first read-only error during CenRep and AppArc startup.
3. 核实可独立分发的测试源码与上游修改所需的许可、归属和对应源码。 / Resolve per-file permissions, notices and corresponding source before distributing tests or patches.

[已测范围与限制 / Tested scope and limitations](devlog/2026-12-22-guest-results.md)

## 2026-12-23 · Next checks / 后续验证

Validate typed input against actual character events, check local message queue cleanup under timeout and reconcile host read-only settings with guest volume attributes. [Recorded results](../results/).

后续将分别核对字符事件、消息队列超时回收及只读卷属性。现有界面观测限定在固定虚拟机中。

## 2026-12-24 · Read-only integration / 只读整合

[Reviewed observations](devlog/2026-12-24-integration.md) cover character events, separate converters and local processes. Next, check the ABI and service dependencies on one input set, then join file reads, descriptors, child lifecycle and a small read-only application registry. Queue timeout recovery remains open. Compare host adapters only after the same fixtures can be reproduced across builds.

先在同一输入基线上核 ABI 与服务依赖，再连通只读文件、描述符、子进程和固定登记入口。待同一组样本可复现后再比较现代宿主适配。

## 2026-12-24 · Process boundaries / 进程边界

[The file and image review](devlog/2026-12-24-file-service.md) identifies two priorities. Test framed replies within the kernel queue limit and bound the wait for a lost decoder callback. Then compare host input adapters using the same 24-byte records.

先验证符合队列上限的分帧响应与解码回调缺失时的有界等待，再用相同的 24 字节记录比对宿主输入适配。

## 2026-12-24 · File selection and service recovery / 文件选择与服务恢复

[Independent worker results](devlog/2026-12-24-independent-workers.md) support a next step of connecting read-only directory selection to bounded name-based decoding. Check notification errors and deadline ties before relying on the service under failure. Compare generated event streams with a local window adapter.

下一步将受控目录中的只读选择接入短名解码，验证通知失败与计时器同时完成的处理，并用相同事件序列对照本地窗口适配。

## 2026-12-24 · Service identity and recovery / 服务身份与恢复

The [read-only selection experiment](devlog/2026-12-24-directory-selection.md) reached the home view. Next, verify the image worker in that same session, reconcile file-close counters, test request identity across sequence rollover and check real window coordinates.

只读目录选择已接入主页。下一步在同一会话核验新图片服务，核对文件关闭计数，测试跨序号边界的请求身份和真实窗口坐标。

## 2026-12-25 · Reopen files from home / 从主页重新打开文件

Connect the [document viewer and two-generation service](devlog/2026-12-25-document-sessions.md) in one session. Check page selection, focus, rejection of late replies, resource recovery and switching between documents and images.

在同一会话中接通文档列表和两代服务，核对页码与焦点、迟到应答拒绝、资源回收和图文切换。

## 2026-12-25 · Keep the user's place / 保留用户操作位置

Extend the [read-only handoff](devlog/2026-12-25-file-handoff.md) to document and image switching. Check focus after failures and track each outstanding request through shutdown. Trace settings flush and volume shutdown before testing persistence.

在只读交接上整合图文切换，核对失败后的焦点与退出时每个待决请求的去向。先梳理配置刷盘和卷关闭顺序，再验证持久化。

## 2026-12-25 · Viewer integration / 查看器集成

Connect the new file browser to both viewers. Check the selected file after a decoding failure and trace each outstanding request to completion. Establish the shutdown and flush order before extending the [restart experiment](devlog/2026-12-25-image-handoff-and-restart.md).

将新文件浏览器接入两个查看器，检查解码失败后的选中项，追踪每个待决请求的终态。扩展跨启动实验前先查明关闭和刷盘顺序。

## 2026-12-26 · Sustained use / 连续使用

Build on the [combined session](devlog/2026-12-26-image-and-document-session.md) with bounded cancellation and repeated switching. Check delayed host input after window retirement. Verify volume geometry before converting byte offsets to narrower fields.

在同次启动切换基础上验证有界取消和重复切换。检查旧窗口退役后的延迟输入。将字节偏移写入较窄字段前先验证卷几何。

### After the [two-page reading test](devlog/2026-12-26-document-selection.md) / 跨页选读之后

Check that the browser and reader agree on file support. Measure pending reads during a return or exit before making responsiveness claims.

下一步核对浏览器与阅读器的支持范围，并测量请求尚未完成时返回和退出的实际行为。
