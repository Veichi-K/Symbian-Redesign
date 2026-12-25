# Boot and kernel

[Results catalogue](../../README.md) · [中文索引](../../README.zh-CN.md)

Two-image ARM64 boot baseline; both reached file services and a command shell. Historical ARM32 and newer ARM64 results are distinct.

**Publication status:** measurements are public; the newer guest result packages, binaries and raw test captures are not included. The independent historical component listed below is released separately.

[Published guest measurements and fixed inputs](../../../docs/devlog/2026-12-22-guest-results.md).

## Released independent source

- [VT100 serial text renderer](serial-text/serial_text.py) (SR-032; original contribution and historical acceptance by GPT-Codex, 2026-11-11 review). Fixed 100×40 grid and H/f, J, K subset; historical CD review and all 14 stream-split checks. Not a full terminal emulator.
- Original and published SHA-256: `799d437e65004fca6d539a79a0d04d415c120a7ec4d2f6a579f1f9387cf35f4e`.
- Copyright 2026 Symbian-Redesign contributors; [Apache-2.0](../../../LICENSES/Apache-2.0.txt), see [explicit grant](../../../LICENSES/LICENSE-GRANTS.md). The source bytes are unchanged; no private input images or test corpora are included.

For future additions, organize by reviewed result and include its provenance, applicable license, build/test instructions and verification status. [License register](../../../LICENSES/LICENSE-GRANTS.md).

## Native guest observations · 2026-12-23

HAL reported a 15625 μs system tick, 1000 μs nano tick and 62.5 MHz fast counter. The fast deltas of 11291562 and 35813813 disagree with elapsed UTC after conversion. Use the named clock for each measurement.

| Scenario | Observed result |
|---|---|
| Timer | Requests of 100000 and 400000 μs gave UTC differences of 110250 and 406250 μs, and 110 and 406 nano ticks. |

[Machine-readable measurements and SHA-256 identities](measurements-2026-12-23.tsv) · [Method and limits](../../../docs/devlog/2026-12-23-native-apps.md) · [License register](../../../LICENSES/LICENSE-GRANTS.md)

Only measurements are published for this review. Programs, patches, system images and raw captures remain outside the release.

## 2026-12-25 · Read-only block I/O and touch input / 只读块设备与触摸输入

With the same disk and touch sequence, the combined kernel brought failed writes from 61 to zero for this workload.

相同磁盘与触摸序列下，组合内核将本次负载的失败写入次数从 61 降至零。

[Measurements / 实测表](restart-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-image-handoff-and-restart.md)
