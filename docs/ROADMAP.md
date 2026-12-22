# Roadmap / 路线图

1. Curate historical toolchain, bootstrap, file-service and UI research into reproducible public evidence where rights permit.
2. Audit standalone host tools and source provenance; publish independently usable components with tests.
3. Track NeoSymbian and its upstream locks; isolate upstream-based adaptations from independent ARM32 history.
4. Verify modern kernel and existing Symbian userland ABI, processes, asynchronous IPC, file services, persistence and core graphics with real guest execution.
5. Integrate modern host/device interfaces and representative software compatibility; OEM GUI customization follows a mature core.

These are goals, not claims of working features. Releases should state exact scope, inputs, verification, limitations and license. / 以上为研究目标，不等于完成；正式成果逐项核实再公布。

## 复核后的重点 / Priorities after the 2026-12-22 review

1. 在隔离的只读环境中验证 BAFL 资源加载、Unicode 与缺失资源处理。 / Check BAFL resource loading, Unicode decoding and missing IDs in isolation.
2. 定位 CenRep、AppArc 启动时最早的只读拒绝。 / Trace the first read-only error during CenRep and AppArc startup.
3. 核实可独立分发的测试源码与上游修改所需的许可、归属和对应源码。 / Resolve per-file permissions, notices and corresponding source before distributing tests or patches.

[已测范围与限制 / Tested scope and limitations](devlog/2026-12-22-guest-results.md)
