# Development history / 研发时间线

This chronology distinguishes the project's independent experimental work from later upstream-based research. Dates are original recorded local dates (UTC+08:00), not backdated Git commits. Public publication began in December 2026. Historical records do not establish priority over any other project.

| Date | Record | Verified historical scope |
|---|---|---|
| 2026-10-20 | Source inventory and restoration planning | Archive and build baseline planning; not a completed reconstruction |
| 2026-10-22 | [SR-013](devlog/2026-10-22-SR-013.md) | Modern ARM ELF → E32 toolchain proof on Windows |
| 2026-10-25 | [SR-026](devlog/2026-10-25-SR-026.md) | Modern QEMU SYBORG-derived host, device tests; no guest instruction execution |
| 2026-10-26 | [SR-027](devlog/2026-10-26-SR-027.md) | Real EKA2 execution reached KernelMain; later initialization blocked |
| 2026-10-29 | [SR-046](devlog/2026-10-29-SR-046.md) | Native CONE application on actual ARM guest, with file and program operations |
| 2026-11-18 | [E32 validator](../independent/e32-tooling/e32strict/) | Accepted host-side strict-format validation |
| 2026-12-18 | Upstream research started | NeoSymbian evaluated as an additional modern kernel/build reference; not the origin of the October experiments |
| 2026-12-22 | First curated public batch | Historical evidence and independent host tooling; no full system image or phone release |

中文：2026 年 10 月的 ARM32/SYBORG 实验先于本项目 12 月 18 日开始研究 NeoSymbian。原始报告记载这些日期，但本仓发布于 12 月，不能据此断言早于 NeoSymbian 的实际项目起点或其前身。我们尊重各项目的独立研究与上游贡献。

## 独立宿主工具复核 / Independent host tools

[2026-11-11 的 UART、FAT16 与 E32 工具](devlog/2026-11-11-host-tools.md)于 2026-12-22 复核并公开测量记录。原始 ARM32 工作与后续样本分列。

[UART, FAT16 and E32 tools from 2026-11-11](devlog/2026-11-11-host-tools.md) were rechecked on 2026-12-22. The record separates historical work from later sample tests.

## 2026-12-20 至 22 日 / 20–22 December 2026

[两套来宾镜像的实验记录](devlog/2026-12-22-guest-results.md)于 12 月 22 日公开。此阶段基于 NeoSymbian 的构建与内核，分别记录上游、局部修改和新增验证程序的作用。

[Guest evidence for two images](devlog/2026-12-22-guest-results.md) was published on 22 December. This line uses NeoSymbian build and kernel work, local adaptations and additional test clients.
