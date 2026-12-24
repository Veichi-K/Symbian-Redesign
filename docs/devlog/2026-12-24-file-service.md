# From file bytes to child applications / 从文件字节到子应用

2026-12-24 · [Results](../../results/README.md) · [中文结果](../../results/README.zh-CN.md) · [Origins](../governance/PROVENANCE.md)

A read-only client converted a 48-byte file into 43 UTF-16 code units and recovered the exact original bytes, including an embedded zero. A separate document launcher opened a valid file, returned from a malformed sample and opened a valid file again. Each launch used a different child process.

只读客户端通过同一 Rust 单元完成双向转换，保留了文件中的零字节。文档启动器在三个不同的子进程中完成有效、损坏、再有效的打开流程。两项实验分别采集，尚未形成完整桌面。

## What the recordings show / 记录能证明什么

| Experiment / 实验 | Observation / 观测 | Limit / 边界 |
|---|---|---|
| [Notifications and FIFO / 通知与队列](../../results/source-reimplementation/kernel-foundation/service-2026-12-24.tsv) | A fresh notification established child exit. The local queue preserved order. 重新订阅后观察到子程序退出，本地队列顺序正确。 | Cancelling a notification alone cannot establish termination. 单凭撤销通知无法确认终态。 |
| [Registry and documents / 注册与文档](../../results/system-reconstruction/system-ui/service-2026-12-24.tsv) | Two fixed launches, then a separate three-document sequence with 329 color samples. 双次启动与三次文档打开分别验收。 | The initial document driver timed out. The completed capture required a parser that checks child records. 首次超时保留，完整记录按包含子应用输出的判据复核。 |
| [File service / 文件服务](../../results/source-reimplementation/storage-services/service-2026-12-24.tsv) | 23 requests were admitted, consumed and released in one process. 单进程内 23 项请求全部回收。 | A separate two-process attempt failed before child launch. A 280-byte reply exceeded the 256-byte queue limit. 另一次跨进程尝试在启动子进程前失败，响应长度超限。 |
| [System pages and images / 系统页与图像](../../results/system-reconstruction/graphics-windowing/service-2026-12-24.tsv) | Three images decoded and one malformed bitmap took the expected error path. The viewer completed nine named cleanup steps. 三次解码成功，一次预期错误，正常释放九步有序。 | An earlier recording contained unreadable step names and was excluded. Shutdown with a permanently pending decoder remains unverified. 旧记录步骤名损坏，未计入。永久待决时的退出未证。 |

## Host layout

| Compiled target / 编译目标 | Pointer / 指针 | long | Host record / 宿主结构 | Wire record / 传输结构 |
|---|---:|---:|---:|---:|
| ARMv5TE EABI | 4 | 4 | 32 | 24 |
| AArch64 bare metal | 8 | 8 | 32 | 24 |
| AArch64 Android | 8 | 8 | 32 | 24 |
| AArch64 Linux ILP32 | 4 | 4 | 32 | 24 |
| x86-64 Windows COFF | 8 | 4 | 32 | 24 |

All sizes are bytes. The [host fixture](../../results/system-reconstruction/device-communication/README.md) passed 37 native checks on an ARM64 Mac. The other five results come from object symbols alone. Four ELF files rebuilt identically. Only the COFF timestamp differed. The local context pointer at offset 24 stays out of the serialized event.

表中单位为字节。只有 Mac ARM64 执行了原生测试，其余五项来自对象符号。四个 ELF 字节一致，COFF 只有时间戳差异。偏移 24 的本地指针不进入传输记录。驱动和整机移植仍待验证。

## Method / 方法

Ten E32 files rebuilt locally on Debian ARM64 matched the recorded disk bytes. One previously verified child was reused. The seven offline reviews checked disk contents, command bytes, process identities, serial output and applicable touch events. A swapped cleanup pair was rejected using the actual serial line endings. Capture duration includes startup. A zero emulator exit code alone cannot establish application success.

本次在本地复编 10 个 E32，另复用 1 个已验子程序。逐条对照盘内程序、命令、进程标识、串口和触摸输入，按真实换行交换两条释放记录后判据拒绝。各实验使用两种固定内核之一，虚拟盘只读，未接网卡。采集时长包含启动，模拟器退出码只描述采集过程。复核未再次运行客体。
