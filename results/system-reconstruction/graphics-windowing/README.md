# Graphics and window system

[Results catalogue](../../README.md) · [中文索引](../../README.zh-CN.md)

Window mode, FBS off-screen bitmap operations, BMP and PNG measurements; no complete desktop.

**Publication status:** measurements are public; the newer guest result packages, binaries and raw test captures are not included. The independent historical component listed below is released separately.

[Published guest measurements and fixed inputs](../../../docs/devlog/2026-12-22-guest-results.md).

## Released independent source

- [Win32/Win64 graphics bridge ABI header](bridge-abi/graphics_bridge.h) (SR-064; original contribution and historical acceptance by GPT-Codex, 2026-11-11 review). Historical target compile/layout verification only; broker communication and live guest requests not demonstrated. Requires a Windows ABI with 32-bit long; not a native macOS LP64 header.
- Original and published SHA-256: `d53a75a978504099141d190f55c0ac6fb7303915a222496cd5597cbaec9845b9`.
- Copyright 2026 Symbian-Redesign contributors; [Apache-2.0](../../../LICENSES/Apache-2.0.txt), see [explicit grant](../../../LICENSES/LICENSE-GRANTS.md). The source bytes are unchanged; no private input images or test corpora are included.

For future additions, organize by reviewed result and include its provenance, applicable license, build/test instructions and verification status. [License register](../../../LICENSES/LICENSE-GRANTS.md).

## Native guest observations · 2026-12-23

The image viewer used ECom, ICL, FBS and a window. Sampled colors came from the guest. The timeout cancellation path remains untested.

| Scenario | Observed result |
|---|---|
| Window redraw | Two redraws of a 96×96 window. Two pixel checks per pass. WS count returned to zero. |
| Image viewer | 9 touches, 10 states, 398 pixel samples. Two 64×64 test images decoded and scaled to 256×256. Both error samples returned −1. |

[Machine-readable measurements and SHA-256 identities](measurements-2026-12-23.tsv) · [Method and limits](../../../docs/devlog/2026-12-23-native-apps.md) · [License register](../../../LICENSES/LICENSE-GRANTS.md)

Only measurements are published for this review. Programs, patches, system images and raw captures remain outside the release.

## 2026-12-24 · Input and drawing / 输入与绘制

The same executable handled a mixed sequence, touch alone and a held key. The held-key result uses corrected pixel coordinates.

同一程序覆盖混合输入、纯触摸和长按。长按结论来自按字模修正坐标后的原始记录重放。

[Measurements / 实测表](integration-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-integration.md)

## 2026-12-24 · Image viewer / 图像查看器

The viewer returned after a malformed bitmap and completed normal shutdown. A decoder that never calls back remains an open case.

查看器从损坏位图返回并完成正常退出。解码器永不回调时的退出仍待验证。

[Measurements / 实测表](service-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-file-service.md)

## 2026-12-24 · Decode and navigation / 解码与导航

Back and Exit took different paths while decoding. The dynamic viewer uses selectors. Short file names were tested separately.

解码待决时，返回和退出分别处理。动态查看器按枚举选择，短文件名服务单独测试。

[Measurements / 实测表](workers-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-independent-workers.md)

## 2026-12-24 · Paged image selection / 图片分页选择

The viewer read a controlled directory. Back restored the list while decoding was pending. Exit waited for worker completion.

查看器枚举受控目录。在解码待决时返回可恢复列表，退出则等待工作进程完成。

[Measurements / 实测表](directory-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-directory-selection.md)

## 2026-12-25 · Image decoding at narrow dimensions / 窄幅图像解码

A directly launched viewer decoded five images, including a single row and a single column.

直接启动的查看器解码了五幅图像，其中两幅分别只有一行和一列。

[Measurements / 实测表](restart-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-image-handoff-and-restart.md)

## 2026-12-26 · Image service lifecycle / 图像服务生命周期

The client received a result for each of nine requests. The service recorded a callback only for the four successful conversions.

客户端收到九个请求各自的结果。四次成功转换各有一次回调。

[Measurements / 实测表](session-2026-12-26.tsv) · [Method / 方法](../../../docs/devlog/2026-12-26-image-and-document-session.md)

## 2026-12-26 · Image requests / 图像请求

[Read-only measurements / 只读实测](selection-2026-12-26.tsv) · [Method and limits / 方法与边界](../../../docs/devlog/2026-12-26-document-selection.md)
