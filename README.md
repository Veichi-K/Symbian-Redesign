# Symbian-Redesign

以标准、通用的 Symbian 系统为基准，结合独立研发与上游开源成果，研究、重建并现代化 Symbian，探索其在 Windows 和 QEMU/ARM32 环境中的运行。

Research, reconstruction and modernization of Symbian based on a standard, general-purpose Symbian system, combining independent work with upstream open-source projects and exploring operation on Windows and QEMU/ARM32.

## 项目状态 / Project status

本项目处于研究和重建阶段。公开仓库将逐步收录经整理的独立成果，以及与上游项目相关的材料。项目目标不代表系统已完成启动或兼容性验证。

The project is in a research and reconstruction phase. This repository will gradually include curated independent work and materials related to upstream projects. The project goals do not imply that boot or compatibility has been verified.

## 首批公开成果 / Initial public research snapshot

- [研究时间线 / Development history](docs/HISTORY.md)
- [架构 / Architecture](docs/ARCHITECTURE.md) · [路线图 / Roadmap](docs/ROADMAP.md)
- [独立 E32 严格格式验证器 / E32 strict-format validator](independent/e32-tooling/e32strict/)
- [原生 CONE 真实客体界面 / Native CONE milestone](docs/devlog/2026-10-29-SR-046.md)
- [更新日志 / Changelog](CHANGELOG.md) · [许可边界 / Licensing notes](LICENSE.md)

历史实验始于 2026-10-20；2026-12-18 开始研究 NeoSymbian 作为现代化参考。历史原始记录与后续上游路线分别标记；不宣称先于其他项目的实际起点。当前仅发布经审查的研究记录和宿主工具，并非完整可运行系统。

Historical experiments started on 2026-10-20; NeoSymbian was evaluated as a modernization reference beginning on 2026-12-18. Historical results and upstream-based work are identified separately. No claim of priority over other projects is made.

## 上游与致谢 / Upstream and attribution

[NeoSymbian/kernel](https://github.com/NeoSymbian/kernel)

[NeoSymbian/build](https://github.com/NeoSymbian/build)

[Phorepoc/symbian-2010](https://github.com/Phorepoc/symbian-2010) — NeoSymbian/build 的上游 / upstream of NeoSymbian/build

感谢上游项目的工作。本仓库不是上述项目的 GitHub fork；具体引用或派生内容的来源、版本、修改与许可将在相应材料中说明。

We acknowledge the work of the upstream projects. This repository is not a GitHub fork of either project. Sources, revisions, changes and licenses for specific referenced or derived materials will be documented alongside them.

## 许可 / Licensing

尚未为本仓库的独立成果指定整体许可证。NeoSymbian/build 和 Phorepoc/symbian-2010 的仓库页面均声明 EPL-1.0；具体内容仍须逐项核验并保留原始版权、许可证和 NOTICE。Symbian 源码、固件及 SDK 的许可和分发条件须分别核实。

No overall license has yet been selected for this repository's independent work. NeoSymbian/build and Phorepoc/symbian-2010 each declare EPL-1.0 at repository level; specific materials must be checked individually, with their original copyright, license and NOTICE retained. Symbian source, firmware and SDK distribution terms require separate verification.
