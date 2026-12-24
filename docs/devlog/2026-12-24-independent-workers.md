# What happens when you leave the viewer mid-decode?

## 解码尚未完成时，返回和退出有什么区别？

2026-12-24 · [Results](../../results/README.md) · [中文目录](../../results/README.zh-CN.md) · [Earlier file study](2026-12-24-file-service.md)

**Back** restored the home view while the image request was pending. The worker completed the request later. A malformed bitmap and a valid recovery followed. **Exit** took a different path on the same read-only disk. The viewer waited for all 4,096 image pixels, requested shutdown and observed the worker exit. Both requests eventually completed. A callback that never arrives remains untested.

**返回**时，请求仍在处理，前台先回到主页。随后后台完成解码，坏图被拒绝，下一张有效图片仍可打开。**退出**时，同一只读盘上的查看器等到 4,096 个像素全部返回后，再请求关闭并确认工作进程退出。两次请求都自然完成，尚未证明永不回调时的最终回收。

## Evidence by component / 分模块证据

| Experiment / 实验 | Measured behavior / 实测 | Scope / 范围 |
|---|---|---|
| [Home view](../../results/system-reconstruction/system-ui/workers-2026-12-24.tsv) | Five launches in one run, with 691 screen samples and 8,192 image pixels. 同一会话五次启动，核对 691 个屏幕色样与 8,192 个图像像素。 | The valid document client ran twice. 有效文档程序启动两次。 |
| [Files and text](../../results/source-reimplementation/storage-services/workers-2026-12-24.tsv) | One test returned a 256-byte file in two frames. Another converted text in a separate Rust worker, rejected malformed input and retried successfully. 两项测试分别验证跨进程读取与转换错误恢复。 | The conversion test uses its own fragment layout. Simultaneous timer and notification completion remains open. 两种协议独立，计时器与通知同时完成的处理尚待验证。 |
| [Image services](../../results/system-reconstruction/graphics-windowing/workers-2026-12-24.tsv) | The viewer displayed 1×1, 17×13 and 64×64 samples. A separate worker accepted restricted short names. 查看器验证三种尺寸，另一服务验证受控短名。 | The viewer still selects by number. Name-based reads use a fixed directory, one frame, dimensions from 1 to 64 and files up to 16 KiB. 短名尚未接入前台，只测了固定目录中的自制样本。 |
| [Input](../../results/system-reconstruction/device-communication/workers-2026-12-24.tsv) | A Mac adapter generated touch gestures and a single key press and release. The guest produced 13 character events. 输入桥生成触摸及一次按下与释放，重复字符来自客体。 | Focus belongs to the test adapter. There was no capture of desktop input or native Windows or Android execution. 焦点为适配器逻辑状态，未捕获桌面输入，未在 Windows 或 Android 上运行。 |

## How results were checked / 如何复核

The four tables cover 14 successful captures on one pinned kernel image with different read-only disks. The 22 program hashes include five previously verified dependencies. Seventeen E32 programs were rebuilt on a local ARM64 Debian system and matched their disk bytes. Three of those programs served as baselines for the later builds. The retained sources reproduced the other 14 programs.

四表使用同一固定内核镜像，磁盘与场景各异。22 个程序中有 5 个既有依赖。本轮本地复编 17 个 E32，均与盘内字节一致。扣除两个早期解码程序和旧主页后，定稿可复编 14 个程序。控制命令、进程标识、双串口及适用的输入回执均单独核对。采集耗时包含启动，模拟器退出码不能单独证明应用通过。

Three earlier runs were excluded. One printed an invalid child identity, one lacked a launch descriptor, and one passed seven functional cases but emitted only 23 of 29 required lines. A later conversion run produced all 29 lines. In the dynamic viewer, two planned vertical positions differed from a nearest-center calculation by one input unit. Their screen pixels and the guest hit records matched.

三次旧运行分别因子进程身份错误、缺少启动描述文件、只输出 23/29 行而排除。修订的转换程序实测完整 29 行。动态查看器有两处纵轴值偏离像素中心公式一个输入单位，反算像素与客体实际命中一致。未据此推断任意文件兼容性。
