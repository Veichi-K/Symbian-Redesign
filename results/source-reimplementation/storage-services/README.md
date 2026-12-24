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

## 2026-12-24 · Read-only files / 只读文件

A C++ client passed a bounded file buffer through a unified Rust conversion unit. The file service ran within one process. The separate two-process trial failed during queue setup.

C++ 客户端将有限长度的文件缓冲区交给统一 Rust 转换单元。文件服务通过范围限于单进程。另一次双进程尝试在创建队列时失败。

[Measurements / 实测表](service-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-file-service.md)

## 2026-12-24 · Read and conversion services / 读取与转换服务

Separate experiments verified a full-width process identity for bounded reads and a Rust conversion worker. Error timing remains open.

两个实验分别验证了有界读取的全宽进程身份和独立 Rust 转换服务。异常时序仍待验证。

[Measurements / 实测表](workers-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-independent-workers.md)
