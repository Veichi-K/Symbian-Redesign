# Loader and runtime

[Results catalogue](../../README.md) · [中文索引](../../README.zh-CN.md)

Dynamic loading and cross-DLL exception observations. Full historical ABI compatibility is not established.

**Publication status:** measurements are public; the newer guest result packages, binaries and raw test captures are not included. The independent historical component listed below is released separately.

[Published guest measurements and fixed inputs](../../../docs/devlog/2026-12-22-guest-results.md).

## Released independent source

- [E32 relocation readback](e32-relocation/e32_relocation.py) (SR-068; original contribution and historical acceptance by GPT-Codex, 2026-11-11 review). Restricted uncompressed ARM E32V ELF-style layout; historical tests returned 45 and 29 relocation words. A later disjoint import-before-data layout is rejected. Not a general E32 validator.
- Original and published SHA-256: `37e2732a31647eacb90141c6c4d66fc899d25725246ccf3982ad7ccaa216c24b`.
- Copyright 2026 Symbian-Redesign contributors; [Apache-2.0](../../../LICENSES/Apache-2.0.txt), see [explicit grant](../../../LICENSES/LICENSE-GRANTS.md). The source bytes are unchanged; no private input images or test corpora are included.

For future additions, organize by reviewed result and include its provenance, applicable license, build/test instructions and verification status. [License register](../../../LICENSES/LICENSE-GRANTS.md).
