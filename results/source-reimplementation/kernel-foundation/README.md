# Kernel and foundation-library source

[Results catalogue](../../README.md) · [中文索引](../../README.zh-CN.md)

Process lifecycle, timers and asynchronous IPC measurements.

**Publication status:** measurements are public; the underlying source, binaries and raw test captures are not included in this module yet.

[Published guest measurements and fixed inputs](../../../docs/devlog/2026-12-22-guest-results.md).

For future additions, organize by reviewed result and include its provenance, applicable license, build/test instructions and verification status. [License register](../../../LICENSES/LICENSE-GRANTS.md).

## Native guest observations · 2026-12-23

Both probes ran inside one process each. They do not establish scheduling fairness or interprocess memory sharing.

| Scenario | Observed result |
|---|---|
| Thread sync | One worker timed out with −33 before acquiring the mutex. Shared value 41 → 42. Thread exit reason 0. |
| Local chunk | 4096-byte pages, 12288-byte limit. Retained data and default fill after recommit checked. Two invalid cases returned −6. |

[Machine-readable measurements and SHA-256 identities](measurements-2026-12-23.tsv) · [Method and limits](../../../docs/devlog/2026-12-23-native-apps.md) · [License register](../../../LICENSES/LICENSE-GRANTS.md)

Only measurements are published for this review. Programs, patches, system images and raw captures remain outside the release.

## 2026-12-24 · Process and shared memory / 进程与共享内存

Two independent probes observed process exits and a bounded exchange through shared memory. Timeouts and broad concurrency remain open.

两组探针分别观察进程终态和有限共享内存交换。超时回收与广泛并发仍待验证。

[Measurements / 实测表](integration-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-integration.md)

## 2026-12-24 · Process notifications and FIFO / 进程通知与请求队列

Cancelling a notification leaves the process lifetime to be checked separately. The queue test observes local ordering only.

撤销通知后仍要独立确认进程终态。队列测试只验证本地顺序。

[Measurements / 实测表](service-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-file-service.md)
