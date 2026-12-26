# Formal research results

[English](README.md) · [简体中文](README.zh-CN.md) · [Project home](../README.md)

This directory is the module-based catalogue for reviewed results. It mirrors the research modules used in the project workspace, without reproducing private paths, unreleased sources or binary images. A result may be recorded as verified without its files being released. Module pages distinguish published evidence from available software. Future publication should place approved source, build recipes, tests and evidence under the corresponding module, preserving per-file attribution and terms.

| Module | Public material |
|---|---|
| [Boot and kernel](system-reconstruction/boot-kernel/) | Published measurements and one independent historical source file; guest packages pending |
| [Storage and file systems](system-reconstruction/storage-filesystem/) | Published measurements and one independent historical source file; guest packages pending |
| [Loader and runtime](system-reconstruction/loader-runtime/) | Published measurements and one independent historical source file; guest packages pending |
| [Graphics and window system](system-reconstruction/graphics-windowing/) | Published measurements and one independent historical source file; guest packages pending |
| [Kernel and foundation-library source](source-reimplementation/kernel-foundation/) | Published measurements; artifact release pending |
| [Storage and service source](source-reimplementation/storage-services/) | Published measurements; artifact release pending |
| [Devices and communication](system-reconstruction/device-communication/) | Reviewed measurements and input identities |
| [System UI and applications](system-reconstruction/system-ui/) | Reviewed measurements and input identities |
| [Independent E32 tooling](independent-tools/e32-tooling/) | Released checker and synthetic tests (linked) |

See [publication policy](../docs/PUBLICATION.md), [license register](../LICENSES/LICENSE-GRANTS.md) and [provenance ledger](../docs/governance/PROVENANCE.md). No complete operating system or firmware is distributed here.

## 2026-12-23 · Native apps and system services

[Method and scope](../docs/devlog/2026-12-23-native-apps.md). Six TSV files contain 19 observations, including expected failures. Each row identifies its kernel image, raw disk and program bytes.

- [Boot and kernel](system-reconstruction/boot-kernel/measurements-2026-12-23.tsv) · 1
- [Kernel and foundation-library source](source-reimplementation/kernel-foundation/measurements-2026-12-23.tsv) · 2
- [Graphics and window system](system-reconstruction/graphics-windowing/measurements-2026-12-23.tsv) · 2
- [Devices and communication](system-reconstruction/device-communication/measurements-2026-12-23.tsv) · 8
- [System UI and applications](system-reconstruction/system-ui/measurements-2026-12-23.tsv) · 5
- [Storage and file systems](system-reconstruction/storage-filesystem/measurements-2026-12-23.tsv) · 1

## 2026-12-24 · Component integration

Nine guest observations cover ten distinct E32 programs. One held-key recording was reassessed after a glyph-coordinate error. [Method and limits](../docs/devlog/2026-12-24-integration.md)

- [Character conversion](source-reimplementation/storage-services/integration-2026-12-24.tsv)
- [Input and drawing](system-reconstruction/graphics-windowing/integration-2026-12-24.tsv)
- [Application lifecycle](system-reconstruction/system-ui/integration-2026-12-24.tsv)
- [Process and shared memory](source-reimplementation/kernel-foundation/integration-2026-12-24.tsv)

## 2026-12-24 · File reads and application recovery

Seven read-only guest observations cover eleven distinct E32 programs. The input layout check is host-only. [Method and limits](../docs/devlog/2026-12-24-file-service.md)

- [Process notifications and FIFO](source-reimplementation/kernel-foundation/service-2026-12-24.tsv)
- [Registration and documents](system-reconstruction/system-ui/service-2026-12-24.tsv)
- [Read-only files](source-reimplementation/storage-services/service-2026-12-24.tsv)
- [Image viewer](system-reconstruction/graphics-windowing/service-2026-12-24.tsv)
- [Host input layout](system-reconstruction/device-communication/README.md)

## 2026-12-24 · Independent workers and input

Four tables record 14 verified runs, including earlier baselines. They cover 22 distinct E32 programs. [Method and limits](../docs/devlog/2026-12-24-independent-workers.md)

- [Host input](system-reconstruction/device-communication/workers-2026-12-24.tsv)
- [Read and conversion services](source-reimplementation/storage-services/workers-2026-12-24.tsv)
- [Decode and navigation](system-reconstruction/graphics-windowing/workers-2026-12-24.tsv)
- [Application launches](system-reconstruction/system-ui/workers-2026-12-24.tsv)

## 2026-12-24 · Directory selection and service checks

Four tables cover 14 guest runs and 19 distinct programs, including four earlier dependencies. [Method and limits](../docs/devlog/2026-12-24-directory-selection.md)

- [Paged image selection](system-reconstruction/graphics-windowing/directory-2026-12-24.tsv)
- [Home and document recovery](system-reconstruction/system-ui/directory-2026-12-24.tsv)
- [Mapped input](system-reconstruction/device-communication/directory-2026-12-24.tsv)
- [Service validation](source-reimplementation/storage-services/directory-2026-12-24.tsv)

## 2026-12-25 · File selection and worker sessions

Three tables cover 12 reviewed guest runs and 26 distinct programs. [Method and limits](../docs/devlog/2026-12-25-document-sessions.md)

- [Document and image navigation](system-reconstruction/system-ui/sessions-2026-12-25.tsv)
- [Document service and request identity](source-reimplementation/storage-services/sessions-2026-12-25.tsv)
- [Queue recovery fixture](system-reconstruction/storage-filesystem/sessions-2026-12-25.tsv)

## 2026-12-25 · File handoff and settings

Three tables cover 8 reviewed guest runs and 17 distinct programs. [Method and limits](../docs/devlog/2026-12-25-file-handoff.md)

- [Open a document from the file list](system-reconstruction/system-ui/handoff-2026-12-25.tsv)
- [Directory entries and previews](system-reconstruction/storage-filesystem/handoff-2026-12-25.tsv)
- [Worker lifecycle and settings](source-reimplementation/storage-services/handoff-2026-12-25.tsv)

## 2026-12-25 · Image handoff and settings across boots

Four tables cover 10 reviewed guest observations and 10 distinct programs. [Method and limits](../docs/devlog/2026-12-25-image-handoff-and-restart.md)

- [Worker exit and settings across boots](source-reimplementation/storage-services/restart-2026-12-25.tsv)
- [Read-only block I/O and touch input](system-reconstruction/boot-kernel/restart-2026-12-25.tsv)
- [Selection after returning from a viewer](system-reconstruction/system-ui/restart-2026-12-25.tsv)
- [Image decoding at narrow dimensions](system-reconstruction/graphics-windowing/restart-2026-12-25.tsv)

## 2026-12-26 · Image service and viewer sessions

Two tables cover four read-only runs and six distinct programs. [Method and limits](../docs/devlog/2026-12-26-image-and-document-session.md)

- [Image service lifecycle](system-reconstruction/graphics-windowing/session-2026-12-26.tsv)
- [Images and text in one session](system-reconstruction/system-ui/session-2026-12-26.tsv)

## 2026-12-26 · Selection across pages

[Image sessions and combined baseline](system-reconstruction/graphics-windowing/selection-2026-12-26.tsv) · [Reader sessions](system-reconstruction/system-ui/selection-2026-12-26.tsv) · [Method and limits](../docs/devlog/2026-12-26-document-selection.md)
