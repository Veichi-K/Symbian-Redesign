# Storage and service source

[Results catalogue](../../README.md) · [中文索引](../../README.zh-CN.md)

Memory streams, object dictionaries, XML and native BAFL resource reads. The published evidence does not establish persistence or absolute resource IDs.

**Publication status:** measurements are public; the underlying source, binaries and raw test captures are not included in this module yet.

[Published guest measurements and fixed inputs](../../../docs/devlog/2026-12-22-guest-results.md).

For future additions, organize by reviewed result and include its provenance, applicable license, build/test instructions and verification status. [License register](../../../LICENSES/LICENSE-GRANTS.md).

## 2026-12-24 · Character conversion / 字符转换

Three separate E32 executables use bounded Rust functions from C++ through a C ABI. File integration is pending.

三个独立 E32 程序用 C++ 经 C ABI 调用有界 Rust 函数。接入真实文件仍待验证。

[Measurements / 实测表](integration-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-integration.md)
