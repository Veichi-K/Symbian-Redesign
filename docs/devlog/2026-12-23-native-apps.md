# Native apps in a virtual machine / 虚拟机中的原生应用

[Results](../../results/) · [中文索引](../../results/README.zh-CN.md) · 2026-12-23

## What changed

A touch-driven example now moves between a home view, files, system information and images in one process. In a separate experiment, two test applications exchanged focus and closed voluntarily. Neither experiment establishes a full phone desktop.

The review covers 19 recorded boots from 22–23 December, including controls. Each row in the module tables pairs SHA-256 identities for the image, uncompressed FAT32 disk and relevant E32 programs with a bounded observation. Capture time is host elapsed time. Returning to the shell and ending capture with host status zero do not prove guest shutdown or service success.

## 如何复核

本次复核 12 月 22 至 23 日留存的 19 组启动记录。逐项核对宿主参数、双份 FAT、盘内 E32、发送命令、进程 UID、两路串口和适用的输入事件。153 个离线反例覆盖输入变动、串口截断、资源计数、错误统计和动态值错配。未重复启动客体。各模块表格公开测量数据和输入摘要，不含原始盘与程序。

集成主页最初在三行动态值上失败。容量和计数器应与同一刷新序列的接口返回值对照。修正判据后重放同一份原始流，36 次触摸产生 37 次重绘，1761 个颜色采样一致。此结果只计一次。另一个双进程用例分别观察到正常关闭和无触摸超时后的协作退出。

## Method and limits / 条件与边界

The host used QEMU virt, GICv3, TCG, four Cortex-A55 CPUs, 512 MiB, a read-only virtio disk and no network interface. The kernel runs AArch64 ILP32 and the guest clients are ARM32 E32. The review checked both FAT copies, program bytes, process UIDs, console input, serial channels and applicable QMP actions. Offline replay rejected 153 altered inputs. The integrated test originally compared three live fields against stale constants. Matching them to the same refresh corrected the check without a second boot.

- A volume reported 0x104 on the input-enabled image. The host disk was still read-only. / 输入候选的卷属性不证明磁盘可写。
- A test app launched despite a background repository error. General configuration and registration readiness remain open. / 测试应用确实启动，后台配置服务仍有错误。
- A local service returned a 20-byte status with no link. The device probe returned −46 and configuration returned −21. / 状态查询成功，未验证联网、硬件缺失或配置成功。

[Upstream references](../upstream/UPSTREAM.md) · [Source record](../governance/PROVENANCE.md) · [Publication policy](../PUBLICATION.md). Publication of these observations adds no software or license grant.
