# Storage and file systems

[Results catalogue](../../README.md) · [中文索引](../../README.zh-CN.md)

Read-only media attributes and native find, cat and variant commands; persistent writes are outside the published baseline.

**Publication status:** measurements are public; the newer guest result packages, binaries and raw test captures are not included. The independent historical component listed below is released separately.

[Published guest measurements and fixed inputs](../../../docs/devlog/2026-12-22-guest-results.md).

## Released independent source

- [Fixed FAT16 readback](fat16-readback/fat16_readback.py) (SR-033; original contribution and historical acceptance by GPT-Codex, 2026-11-11 review). 64 MiB short-name FAT16 volumes with 512-byte sectors; tested a three-byte file, writable-stream rejection and inconsistent FAT tables. Read-only input only.
- Original and published SHA-256: `ee5e21f6795fb91cb6b6c7861746c0fc0416be9f97b33233f8db1913315afc5a`.
- Copyright 2026 Symbian-Redesign contributors; [Apache-2.0](../../../LICENSES/Apache-2.0.txt), see [explicit grant](../../../LICENSES/LICENSE-GRANTS.md). The source bytes are unchanged; no private input images or test corpora are included.

For future additions, organize by reviewed result and include its provenance, applicable license, build/test instructions and verification status. [License register](../../../LICENSES/LICENSE-GRANTS.md).

## Native guest observations · 2026-12-23

The browser exercised a fixed fixture directory. No write or persistence test was performed.

| Scenario | Observed result |
|---|---|
| File browser | 17 touches, 18 states, 764 pixel samples. Text previews of 40 and 31 bytes, paging, an empty directory and rejection of binary preview. |

[Machine-readable measurements and SHA-256 identities](measurements-2026-12-23.tsv) · [Method and limits](../../../docs/devlog/2026-12-23-native-apps.md) · [License register](../../../LICENSES/LICENSE-GRANTS.md)

Only measurements are published for this review. Programs, patches, system images and raw captures remain outside the release.

## 2026-12-25 · Queue recovery fixture / 队列恢复实验

Two native processes exchanged messages in eight sessions. The fixture isolates queue behavior and performs no file I/O.

两个原生进程在八次会话中交换消息。该夹具单独验证队列行为，没有读写文件。

[Measurements / 实测表](sessions-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-document-sessions.md)

## 2026-12-25 · Directory entries and previews / 目录条目与预览

The browser enumerated a controlled read-only directory and handled preview failures.

浏览器枚举受控只读目录，并处理预览失败。

[Measurements / 实测表](handoff-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-file-handoff.md)
