# 正式研究成果

[English](README.md) · [简体中文](README.zh-CN.md) · [项目首页](../docs/README.zh-CN.md)

本目录按本地正式成果的模块分类建立公开目录。已验收不等于已公开：各模块区分实测记录和已经可以取得的源代码。后续将通过权利审查的源码、构建脚本、测试与证据分别存放到所属模块，并保留来源与具体许可证。此处不复制内部路径、未获许可的原始资料或镜像。

| 模块 | 当前公开内容 |
|---|---|
| [引导与内核](system-reconstruction/boot-kernel/) | 已公开测量记录及一份独立历史源码；新来宾成果包待发布 |
| [存储与文件系统](system-reconstruction/storage-filesystem/) | 已公开测量记录及一份独立历史源码；新来宾成果包待发布 |
| [装载与运行库](system-reconstruction/loader-runtime/) | 已公开测量记录及一份独立历史源码；新来宾成果包待发布 |
| [图形与窗口系统](system-reconstruction/graphics-windowing/) | 已公开测量记录及一份独立历史源码；新来宾成果包待发布 |
| [内核与底层库源码](source-reimplementation/kernel-foundation/) | 已公开测量记录；成果文件待按许可发布 |
| [存储与服务源码](source-reimplementation/storage-services/) | 已公开测量记录；成果文件待按许可发布 |
| [设备驱动与通信](system-reconstruction/device-communication/) | 已核实测数据与输入摘要 |
| [系统界面与应用](system-reconstruction/system-ui/) | 已核实测数据与输入摘要 |
| [独立 E32 工具](independent-tools/e32-tooling/) | 已公开验证器及合成测试（链接） |

[公开发布流程](../docs/PUBLICATION.md) · [授权清单](../LICENSES/LICENSE-GRANTS.md) · [来源台账](../docs/governance/PROVENANCE.md)。当前未分发完整操作系统或手机固件。

## 2026-12-23 · 原生应用与系统服务实测

[方法与范围](../docs/devlog/2026-12-23-native-apps.md)。下列六份 TSV 共 19 条实测记录，含预期失败对照。每行记录内核、原盘及程序的 SHA-256。

- [引导与内核](system-reconstruction/boot-kernel/measurements-2026-12-23.tsv) · 1
- [内核与底层库源码](source-reimplementation/kernel-foundation/measurements-2026-12-23.tsv) · 2
- [图形与窗口系统](system-reconstruction/graphics-windowing/measurements-2026-12-23.tsv) · 2
- [设备驱动与通信](system-reconstruction/device-communication/measurements-2026-12-23.tsv) · 8
- [系统界面与应用](system-reconstruction/system-ui/measurements-2026-12-23.tsv) · 5
- [存储与文件系统](system-reconstruction/storage-filesystem/measurements-2026-12-23.tsv) · 1

## 2026-12-24 · 组件整合

9 组客体记录涉及 10 个不同的 E32 程序。长按场景按字模校正后复核，同一份记录只计一次。 [方法与限制](../docs/devlog/2026-12-24-integration.md)

- [字符转换](source-reimplementation/storage-services/integration-2026-12-24.tsv)
- [输入与绘制](system-reconstruction/graphics-windowing/integration-2026-12-24.tsv)
- [应用生命周期](system-reconstruction/system-ui/integration-2026-12-24.tsv)
- [进程与共享内存](source-reimplementation/kernel-foundation/integration-2026-12-24.tsv)

## 2026-12-24 · 文件读取与应用恢复

7 组只读客体记录覆盖 11 个不同的 E32 程序。输入布局另按宿主实验记录。 [方法与限制](../docs/devlog/2026-12-24-file-service.md)

- [进程通知与请求队列](source-reimplementation/kernel-foundation/service-2026-12-24.tsv)
- [应用注册与文档](system-reconstruction/system-ui/service-2026-12-24.tsv)
- [只读文件](source-reimplementation/storage-services/service-2026-12-24.tsv)
- [图像查看器](system-reconstruction/graphics-windowing/service-2026-12-24.tsv)
- [宿主输入布局](system-reconstruction/device-communication/README.md)

## 2026-12-24 · 独立服务与输入交互

四份表记录 14 组通过的运行证据，含前置对照，共涉及 22 个不同的 E32 程序。 [方法与限制](../docs/devlog/2026-12-24-independent-workers.md)

- [宿主输入](system-reconstruction/device-communication/workers-2026-12-24.tsv)
- [读取与转换服务](source-reimplementation/storage-services/workers-2026-12-24.tsv)
- [解码与导航](system-reconstruction/graphics-windowing/workers-2026-12-24.tsv)
- [应用启动](system-reconstruction/system-ui/workers-2026-12-24.tsv)

## 2026-12-24 · 目录选择与服务校验

四份表涵盖 14 组客体运行及 19 个不同的程序，其中 4 个为既有依赖。 [方法与限制](../docs/devlog/2026-12-24-directory-selection.md)

- [图片分页选择](system-reconstruction/graphics-windowing/directory-2026-12-24.tsv)
- [主页与文档恢复](system-reconstruction/system-ui/directory-2026-12-24.tsv)
- [输入映射](system-reconstruction/device-communication/directory-2026-12-24.tsv)
- [服务校验](source-reimplementation/storage-services/directory-2026-12-24.tsv)

## 2026-12-25 · 文件选择与工作进程会话

三份测量表覆盖 12 组通过复核的客体运行和 26 个不同的程序。 [方法与限制](../docs/devlog/2026-12-25-document-sessions.md)

- [文档与图片导航](system-reconstruction/system-ui/sessions-2026-12-25.tsv)
- [文档服务与请求身份](source-reimplementation/storage-services/sessions-2026-12-25.tsv)
- [队列恢复实验](system-reconstruction/storage-filesystem/sessions-2026-12-25.tsv)

## 2026-12-25 · 文件交接与配置服务

三份测量表覆盖 8 组通过复核的客体运行和 17 个不同的程序。 [方法与限制](../docs/devlog/2026-12-25-file-handoff.md)

- [从文件列表打开文档](system-reconstruction/system-ui/handoff-2026-12-25.tsv)
- [目录条目与预览](system-reconstruction/storage-filesystem/handoff-2026-12-25.tsv)
- [工作进程与配置服务](source-reimplementation/storage-services/handoff-2026-12-25.tsv)

## 2026-12-25 · 图文交接与跨启动配置

四份测量表覆盖 10 组经复核的客体观测和 10 个不同的程序。 [方法与限制](../docs/devlog/2026-12-25-image-handoff-and-restart.md)

- [工作进程退出与跨启动配置](source-reimplementation/storage-services/restart-2026-12-25.tsv)
- [只读块设备与触摸输入](system-reconstruction/boot-kernel/restart-2026-12-25.tsv)
- [查看器返回后的文件选择](system-reconstruction/system-ui/restart-2026-12-25.tsv)
- [窄幅图像解码](system-reconstruction/graphics-windowing/restart-2026-12-25.tsv)

## 2026-12-26 · 图像服务与图文应用切换

两份测量表覆盖四次只读运行和六个程序。 [方法与限制](../docs/devlog/2026-12-26-image-and-document-session.md)

- [图像服务生命周期](system-reconstruction/graphics-windowing/session-2026-12-26.tsv)
- [同次启动切换图文](system-reconstruction/system-ui/session-2026-12-26.tsv)

## 2026-12-26 · 跨页选择与连续读取

[图像与基线联测](system-reconstruction/graphics-windowing/selection-2026-12-26.tsv) · [文档与联测](system-reconstruction/system-ui/selection-2026-12-26.tsv) · [测试方法与边界](../docs/devlog/2026-12-26-document-selection.md)
