# Selecting images by file name

## 用文件名选择图片

2026-12-24 · [Measurements](../../results/README.md) · [中文实测目录](../../results/README.zh-CN.md) · [Earlier worker study](2026-12-24-independent-workers.md)

The viewer now reads the names in a test directory. It listed nine of ten entries across three pages. The test included identical image content under different names and a malformed file. Leaving the viewer during a decode produced two observable outcomes. Back restored the list before the request completed. Exit deferred shutdown until the worker finished.

查看器直接读取测试目录的文件名，10 项中有 9 项进入三页列表。样本包括内容相同、名称不同的图片以及损坏文件。解码仍在进行时，返回操作先恢复列表，退出操作则等待工作进程完成。

| Observation / 观测 | Result / 结果 |
|---|---|
| Home session / 主页会话 | 40 touches · 5 launches · 811 color samples / 40 次触摸、5 次启动、811 个屏幕色样 |
| Image data in that session / 该会话图像数据 | 4,761 pixels / 4761 个像素 |
| Separate image worker / 独立图片服务 | 9 name checks agreed, 1 invalid · 4,539 pixels / 9 次短名检查一致，含 1 个非法输入，4539 个像素 |
| Separate document client / 独立文档客户端 | 14 frame checks agreed at 4 sites / 4 处共 14 次帧校验一致 |

The home session used the earlier image worker. A separate experiment connected a Rust short-name checker to the image service. Its scope is a restricted 8.3 name, a fixed directory and single-frame BMP or PNG fixtures up to 16 KiB and 64 pixels per side. The Rust objects target 32-bit ARMv8-A. The tests give no performance comparison or physical-device result.

主页会话沿用先前的图像进程，另一组实验将 Rust 短名校验接入图片服务。范围限固定目录、受限 8.3 短名、文件不超过 16 KiB、每边不超过 64 像素的单帧 BMP 或 PNG 样本。Rust 对象面向 32 位 ARMv8-A。本轮没有性能对比或真机结论。

**Evidence limits / 证据边界**

The legacy request checker accepts a nonzero 32-bit sequence but echoes only its low 16 bits. For example, 1 and 65537 have the same echo. The tests preserve this behavior. An incomplete server integration with inconsistent close counts is excluded. Deadline races were tested with host doubles. A corrected coordinate transform drove QEMU from generated input. Live window input remains unverified.

旧请求以 32 位非零序号为准，回显仅保留低 16 位，序号 1 与 65537 会得到相同回显。本次保留旧行为。关闭计数冲突的服务端联调没有计入通过结果。截止竞态仅经宿主替身验证。修正的坐标变换以合成输入驱动 QEMU，新窗口真实输入仍待验证。

The [upstream environment](../upstream/UPSTREAMS.lock.tsv) supplies the platform and toolchain. These measurements describe project experiments and do not extend [existing license grants](../../LICENSES/LICENSE-GRANTS.md).

平台与工具链沿用已记录的上游环境。此次公开范围限实验测量及说明，原有许可范围保持不变。
