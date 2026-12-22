# Symbian-Rebuild/Redesign

## 项目初心 / Why this project exists

Symbian系统、Nokia手机给我们留下了那个时代不可磨灭的记忆。为了致敬Nokia及Symbian系统在当年带给我们的欢声笑语，也为了怀念我们过去的自己，在此重新将尘封已久的Symbian系统捡起，我打算以S60v5为基础重构Symbian系统，使其得以在当今先进的设备中工作，或者在其他平台上模拟运行。希望各位喜欢诺基亚、Symbian系统的朋友可以聚在一起重新开发和设计这个曾经为王的系统，让他焕发新生。

Symbian and Nokia phones left us with unforgettable memories of an era. To pay tribute to the joy Nokia and Symbian once brought us, and to reconnect with who we were back then, I am bringing Symbian out of the archives. My goal is to rebuild it on the foundations of S60v5 so that it can run on modern devices or be emulated on other platforms. I hope fellow Nokia and Symbian enthusiasts can come together to develop and redesign this once-dominant operating system, and breathe new life into it.

以标准、通用的 Symbian 系统为基准，结合独立研发与上游开源成果，研究、重建并现代化 Symbian，探索其在 Windows 和 QEMU/ARM32 环境中的运行。

Research, reconstruction and modernization of Symbian based on a standard, general-purpose Symbian system, combining independent work with upstream open-source projects and exploring operation on Windows and QEMU/ARM32.

## 项目状态 / Project status

在指定的 QEMU 虚拟机中，我们已验证 ARM64 内核能够启动文件服务与命令行，并运行 ARM32 E32 程序。八项只读复跑覆盖介质属性、跨库异常、异步通信、内存图形与编解码、内存流和 XML。CenRep 与 AppArc 仍受阻，完整桌面与现代设备适配尚未验证。

In a specific QEMU configuration, an ARM64 kernel reached file services and a shell and ran ARM32 E32 programs. Eight read-only repeat runs covered media reporting, C++ exceptions, asynchronous IPC, graphics and codecs, memory streams and XML. CenRep and AppArc remain blocked. A full desktop and modern device support remain unverified.

- [虚拟机实测与输入哈希 / Guest measurements and input hashes](docs/devlog/2026-12-22-guest-results.md)
- [早期独立工具复核 / Independent host tool review](docs/devlog/2026-11-11-host-tools.md)

## 首批公开成果 / Initial public research snapshot

- [研究时间线 / Development history](docs/HISTORY.md)
- [架构 / Architecture](docs/ARCHITECTURE.md) · [路线图 / Roadmap](docs/ROADMAP.md)
- [独立 E32 严格格式验证器 / E32 strict-format validator](independent/e32-tooling/e32strict/)
- [原生 CONE 真实客体界面 / Native CONE milestone](docs/devlog/2026-10-29-SR-046.md)
- [更新日志 / Changelog](docs/CHANGELOG.md) · [许可边界 / Licensing notes](LICENSE.md)

历史实验始于 2026-10-20；2026-12-18 开始研究 NeoSymbian 作为现代化参考。历史原始记录与后续上游路线分别标记；不宣称先于其他项目的实际起点。当前仅发布经审查的研究记录和宿主工具，并非完整可运行系统。

Historical experiments started on 2026-10-20; NeoSymbian was evaluated as a modernization reference beginning on 2026-12-18. Historical results and upstream-based work are identified separately. No claim of priority over other projects is made.

## 公开项目治理 / Project governance

[许可与许可证原文 / License policy](LICENSE.md) · [来源台账 / Provenance](docs/governance/PROVENANCE.md) · [上游关系 / Upstream](docs/upstream/UPSTREAM.md) · [致谢 / Acknowledgements](docs/governance/ACKNOWLEDGEMENTS.md)

[贡献指南 / Contributing](.github/CONTRIBUTING.md) · [公开发布流程 / Publication workflow](docs/PUBLICATION.md) · [安全报告 / Security](.github/SECURITY.md) · [独立项目声明 / Disclaimer](docs/governance/DISCLAIMER.md)

## 仓库目录 / Repository layout

- [docs/](docs/) — 研究记录、技术架构与项目治理 / Research records, architecture and governance
- [docs/upstream/](docs/upstream/) — 来源、上游项目及固定版本 / Sources, upstream relationships and pinned revisions
- [LICENSES/](LICENSES/) — 许可证原文及明确授权范围 / License texts and explicit grants
- [independent/](independent/) — 独立研发成果 / Independent research and software
- [.github/](.github/) — 贡献与安全报告规则 / Contribution and security policies

## 上游与致谢 / Upstream and attribution

[NeoSymbian/kernel](https://github.com/NeoSymbian/kernel)

[NeoSymbian/build](https://github.com/NeoSymbian/build)

[Phorepoc/symbian-2010](https://github.com/Phorepoc/symbian-2010) — NeoSymbian/build 的上游 / upstream of NeoSymbian/build

感谢上游项目的工作。本仓库不是上述项目的 GitHub fork；具体引用或派生内容的来源、版本、修改与许可将在相应材料中说明。

We acknowledge the work of the upstream projects. This repository is not a GitHub fork of either project. Sources, revisions, changes and licenses for specific referenced or derived materials will be documented alongside them.

## 许可 / Licensing

本仓库采用按来源分类的许可治理，已明确授权的独立 E32 软件采用 Apache-2.0，指定的项目自研文字采用 CC BY 4.0；具体范围见 [许可清单](LICENSES/LICENSE-GRANTS.md)，不设全仓统一许可证。NeoSymbian/build 和 Phorepoc/symbian-2010 的仓库页面均声明 EPL-1.0；具体内容仍须逐项核验并保留原始版权、许可证和 NOTICE。Symbian 源码、固件及 SDK 的许可和分发条件须分别核实。

The repository uses per-origin licensing governance, with Apache-2.0 for the specifically designated independent E32 software and CC BY 4.0 for listed original text; see [the license register](LICENSES/LICENSE-GRANTS.md). There is no blanket license. NeoSymbian/build and Phorepoc/symbian-2010 each declare EPL-1.0 at repository level; specific materials must be checked individually, with their original copyright, license and NOTICE retained. Symbian source, firmware and SDK distribution terms require separate verification.
