<div align="center">
  <img src="../assets/branding/project-banner.webp" alt="Symbian Rebuild：从经典移动系统走向现代平台" width="100%">
  <p><sub>项目概念图，非系统实机运行截图。</sub></p>
  <p><strong>让 Symbian 在现代设备上焕发新生。</strong></p>
  <p><a href="../README.md">English</a> · <strong>简体中文</strong></p>
  <p><a href="#项目状态">项目进展</a> · <a href="../results/README.zh-CN.md">正式成果</a> · <a href="HISTORY.md">研究时间线</a> · <a href="ROADMAP.md">路线图</a> · <a href="CHANGELOG.md">更新日志</a> · <a href="../.github/CONTRIBUTING.md">贡献指南</a></p>
</div>

## 项目初心

Symbian系统、Nokia手机给我们留下了那个时代不可磨灭的记忆。为了致敬Nokia及Symbian系统在当年带给我们的欢声笑语，也为了怀念我们过去的自己，在此重新将尘封已久的Symbian系统捡起，我打算以S60v5为基础重构Symbian系统，使其得以在当今先进的设备中工作，或者在其他平台上模拟运行。希望各位喜欢诺基亚、Symbian系统的朋友可以聚在一起重新开发和设计这个曾经为王的系统，让他焕发新生。

以通用 Symbian 系统为基准，结合独立研发与上游开源成果，探索现代化的 Symbian 核心。

## 项目状态

> **研究实验阶段。** 尚非完整可用系统，也未发布可刷写手机固件。

在 QEMU 中，ARM64 内核运行 ARM32 E32 应用。一次只读会话中，文件浏览器在图像损坏报错后继续显示另一幅图并打开文档，三次返回均保留原选中项。此前已验证模拟器正常退出后可读回配置。客体有序关机、断电恢复、完整桌面和现代硬件支持仍待验证。

- [文档列表如何提示不支持的文件](devlog/2026-12-26-document-selection.md) · [五次只读实测](../results/README.zh-CN.md)
- [同次启动切换图文应用](devlog/2026-12-26-image-and-document-session.md) · [实测数据](../results/README.zh-CN.md)
- [图文交接与跨启动配置](devlog/2026-12-25-image-handoff-and-restart.md) · [实测数据](../results/README.zh-CN.md)
- [从文件列表打开文档并返回](devlog/2026-12-25-file-handoff.md) · [实测数据](../results/README.zh-CN.md)
- [文件选择与工作进程会话](devlog/2026-12-25-document-sessions.md) · [实测数据](../results/README.zh-CN.md)
- [目录选择与服务校验](devlog/2026-12-24-directory-selection.md) · [四份测量表](../results/README.zh-CN.md)
- [独立服务与输入交互](devlog/2026-12-24-independent-workers.md) · [四份测量表](../results/README.zh-CN.md)
- [只读文件往返、文档恢复与图像查看](devlog/2026-12-24-file-service.md) · [七项客体观测](../results/README.zh-CN.md)
- [字符转换、输入、进程退出与共享内存](devlog/2026-12-24-integration.md) · [九项观测](../results/README.zh-CN.md)
- [原生应用实测与六份测量表](../results/README.zh-CN.md) · [复核方法](devlog/2026-12-23-native-apps.md)
- [虚拟机实测与输入哈希](devlog/2026-12-22-guest-results.md)
- [早期独立工具复核](devlog/2026-11-11-host-tools.md)

<div align="center">
  <img src="../independent/cone-demo/sr046-native-cone.png" alt="历史 ARM32 QEMU 客体运行原生 CONE 应用的截图" width="520">
  <p><em>2026-10-29 原生 CONE 历史成果，非已还原的 S60 桌面。</em></p>
</div>

## 研究与成果

- [按模块查阅正式成果](../results/README.zh-CN.md)
- [研发时间线](HISTORY.md)
- [架构](ARCHITECTURE.md) · [路线图](ROADMAP.md)
- [独立 E32 严格格式验证器](../independent/e32-tooling/e32strict/)
- [原生 CONE 真实客体界面](devlog/2026-10-29-SR-046.md)
- [更新日志](CHANGELOG.md)

历史实验始于 2026-10-20；2026-12-18 开始研究 NeoSymbian 作为现代化参考。历史原始记录与后续上游路线分别标记；不宣称先于其他项目的实际起点。公开仓收录经过整理和独立验证的研究成果，并非完整可运行系统。

## 仓库目录

| 目录 | 内容 |
|---|---|
| [docs/](./) | 研究记录、技术架构与项目治理 |
| [docs/upstream/](upstream/) | 来源、上游项目及固定版本 |
| [results/](../results/README.zh-CN.md) | 按模块分类的正式成果及公开状态 |
| [independent/](../independent/) | 独立研发成果 |
| [LICENSES/](../LICENSES/) | 许可证原文及明确授权范围 |
| [.github/](../.github/) | 贡献与安全报告规则 |

## 上游与致谢

- [NeoSymbian/kernel](https://github.com/NeoSymbian/kernel)
- [NeoSymbian/build](https://github.com/NeoSymbian/build)
- [Phorepoc/symbian-2010](https://github.com/Phorepoc/symbian-2010)（NeoSymbian/build 的上游）

感谢这些项目及贡献者的工作。本仓库为独立项目而非上述项目的 GitHub fork。具体引用或派生内容的来源、版本、修改与许可将分别记录。

[上游关系](upstream/UPSTREAM.md) · [致谢](governance/ACKNOWLEDGEMENTS.md) · [来源台账](governance/PROVENANCE.md)

## 贡献与许可

欢迎技术交流及可复现的贡献。

[贡献指南](../.github/CONTRIBUTING.md) · [公开发布流程](PUBLICATION.md) · [安全报告](../.github/SECURITY.md) · [独立项目声明](governance/DISCLAIMER.md)

本仓库按照来源及具体授权管理许可证。指定的独立 E32 软件及四份历史自研源码采用 Apache-2.0，列明的自研文字采用 CC BY 4.0；不设全仓统一许可证。NeoSymbian/build 和 Phorepoc/symbian-2010 的仓库页面均声明 EPL-1.0；具体内容仍须逐项核验并保留原始版权、许可证和 NOTICE。历史源码、固件和 SDK 的许可与分发条件须分别核实。

[许可政策](../LICENSE.md) · [授权清单](../LICENSES/LICENSE-GRANTS.md)

对于今后权利明确且逐项声明的新增独立自研组件，项目选择 [MITNC-1.0（MIT + No Claude）](../LICENSES/MITNC-1.0.txt)。旧有许可保持不变，这不是全仓限制，也不是 OSI 认可的开源许可证。
