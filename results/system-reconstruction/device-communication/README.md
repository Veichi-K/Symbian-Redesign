# Devices and communication

[Results catalogue](../../README.md) · [简体中文](../../README.zh-CN.md)

## Native guest observations · 2026-12-23

The startup comparison used the same disk with two different images. An access denial does not establish that a file or device is missing. The isolated service remained pending until the guest was discarded. No network adapter or traffic was involved.

| Scenario | Observed result |
|---|---|
| Keyboard only | Keyboard present, no digitiser. The pointer wait ended with −33, as expected for this control. |
| Keyboard and tablet | A key, pointer down and up, focus change and B key. Digitiser 539×1079. |
| No input | No pointer or keyboard detected. No event injected. The menu left cleanly. |
| Tablet | Three selections. The guest reported a pointer and no keyboard. |
| Startup comparison | Connection returned −21 after 14000 μs. The startup process panicked with −21. Only error propagation was demonstrated. |
| Startup baseline | Connection attempt timed out with −33 after 6016500 μs. Access denied on ten Z paths and eight C paths. |
| Service absent | Session connection −1. The diagnostic reported exit 2 and the guest recorded exit 2. |
| Isolated service | Connect and status returned 0 with a 20-byte reply. Link down, no bearer, IP 0.0.0.0. Probe −46, configuration −21, client exit 2. |

[Machine-readable measurements and SHA-256 identities](measurements-2026-12-23.tsv) · [Method and limits](../../../docs/devlog/2026-12-23-native-apps.md) · [License register](../../../LICENSES/LICENSE-GRANTS.md)

Only measurements are published for this review. Programs, patches, system images and raw captures remain outside the release.

## 2026-12-24 · Host input layout / 宿主输入布局

The native ARM64 Mac fixture passed 37 checks. Five cross-compiled objects agreed on a 24-byte event record without a local pointer. The [layout table](../../../docs/devlog/2026-12-24-file-service.md#host-layout) lists the data models. None of those five targets ran the fixture.

Mac ARM64 原生测试通过 37 项。五个交叉编译对象的事件记录均为 24 字节，不携带宿主指针。只读出了目标布局，尚未在这些目标上执行。

## 2026-12-24 · Host input / 宿主输入

Generated gestures and a held key crossed the Mac bridge into a QEMU guest. Focus is local adapter state.

Mac 生成的触摸和长按进入 QEMU 客体。焦点只表示适配器内部状态。

[Measurements / 实测表](workers-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-independent-workers.md)

## 2026-12-24 · Mapped input / 输入映射

Synthetic window coordinates produced real guest input. Corrected mapping in a live AppKit window still requires a separate test.

合成窗口坐标驱动了客体实际输入。修正后的 AppKit 窗口仍需单独实测。

[Measurements / 实测表](directory-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-directory-selection.md)
