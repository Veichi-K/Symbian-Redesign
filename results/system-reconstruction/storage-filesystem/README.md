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
