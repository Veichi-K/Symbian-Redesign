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

## 2026-12-24 · Service validation / 服务校验

Rust frame checks ran in a document client and short-name checks ran in an image worker. The legacy request grammar was measured separately.

文档客户端使用 Rust 校验帧，图片进程使用 Rust 校验短名。旧请求语法另行测量。

[Measurements / 实测表](directory-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-directory-selection.md)

## 2026-12-25 · Document service and request identity / 文档服务与请求身份

A standalone client reused sequence numbers across two worker generations. The reply carried the generation and both halves of each 32-bit sequence.

独立客户端在两代工作进程中复用序号。应答携带代次和 32 位序号的高低两部分。

[Measurements / 实测表](sessions-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-document-sessions.md)

## 2026-12-25 · Worker lifecycle and settings / 工作进程与配置服务

Two worker studies cover normal termination. A separate settings experiment checked readback across processes in one boot.

两次工作进程实验覆盖正常退出。另一次配置实验验证了同次启动中的跨进程读回。

[Measurements / 实测表](handoff-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-file-handoff.md)

## 2026-12-25 · Worker exit and settings across boots / 工作进程退出与跨启动配置

Both workers exited normally. In a separate three-boot comparison, a new emulator process read the updated value on the same disk copy.

两个工作进程均正常退出。另一次三次启动对照中，新模拟器进程在同一磁盘副本读到了更新值。

[Measurements / 实测表](restart-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-image-handoff-and-restart.md)
