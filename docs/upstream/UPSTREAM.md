# Upstream relationships / 上游关系

Symbian Rebuild (formerly Symbian-Redesign) is an independent project and public research hub, not a GitHub fork of NeoSymbian. The existing internal development repository remains separate.

We study historical Symbian source and the work of [SymbianSource](https://github.com/SymbianSource), [Phorepoc/symbian-2010](https://github.com/Phorepoc/symbian-2010), and [NeoSymbian](https://github.com/NeoSymbian). See [SOURCES.md](SOURCES.md) for archive provenance leads and redistribution boundaries.

## Recorded upstream references / 已记录参考版本

| Repository | Recorded revision | Role |
|---|---|---|
| [NeoSymbian/build](https://github.com/NeoSymbian/build) | [6e07ad27052c81cfda2ba2324a2f9d0e1371df72](https://github.com/NeoSymbian/build/commit/6e07ad27052c81cfda2ba2324a2f9d0e1371df72) | Fixed historical build baseline used in the post-Dec-18 research line |
| [NeoSymbian/kernel](https://github.com/NeoSymbian/kernel) | [6bbd51cbbd4b2b326beeb49065fb71ebefb9e809](https://github.com/NeoSymbian/kernel/commit/6bbd51cbbd4b2b326beeb49065fb71ebefb9e809) | Matching fixed AArch64 kernel baseline for the same research line |
| [NeoSymbian/docs](https://github.com/NeoSymbian/docs) | [ac87e024f210bb02f682db24ea910587399384bd](https://github.com/NeoSymbian/docs/commit/ac87e024f210bb02f682db24ea910587399384bd) | Historical documentation reference observed Dec 21; not a dependency lock |
| [NeoSymbian/neoqemu](https://github.com/NeoSymbian/neoqemu) | [f9e2369a4bb108e430c965878ef695743afb9983](https://github.com/NeoSymbian/neoqemu/commit/f9e2369a4bb108e430c965878ef695743afb9983) | Historical emulator repository reference observed Dec 21; not a dependency lock |

These commits are provenance pointers, not the complete build lock and not claims that the public repo includes or runs those sources. The October ARM32 research predates the project's evaluation of NeoSymbian on Dec 18, but no priority claim is made over the upstream project or its predecessors.

## Fork and collaboration policy / 派生与协作

- Keep this primary repository independent. Only fork a particular upstream repository when a concrete modification merits separate maintenance and provenance review.
- Document each fork's origin, base commit, applicable per-file licenses, patch set and test evidence. Upstream code must not be reattributed to this project.
- No proactive contact of upstream maintainers or automatic upstream PRs at this stage. When there is a substantive technical reason, the maintainer can approve a separate collaboration proposal.

中文：公开仓独立建设；只有实际需要维护上游修改时才建立对应 Fork，不提前创建空派生仓或造成上游认可、关联的误解。

## 2026-12-22 · 来宾实验的来源 / Guest experiment sources

| Component | Fixed source and observed terms | Use |
|---|---|---|
| Build | [NOTICE](https://github.com/NeoSymbian/build/blob/6e07ad27052c81cfda2ba2324a2f9d0e1371df72/NOTICE) distinguishes the EPL-1.0 lineage and Apache-2.0 marked contributions | E32 emission and import handling adapted in the experiments. No blanket assignment to unmarked files. |
| Block driver | [a64_blk.cpp](https://github.com/NeoSymbian/kernel/blob/6bbd51cbbd4b2b326beeb49065fb71ebefb9e809/baseport/arm64/common/specific/a64_blk.cpp), its header and [virtio_blk.cpp](https://github.com/NeoSymbian/kernel/blob/6bbd51cbbd4b2b326beeb49065fb71ebefb9e809/baseport/arm64/virt_assp/virtio_blk.cpp) carry Apache-2.0. [a64_medblk.cpp](https://github.com/NeoSymbian/kernel/blob/6bbd51cbbd4b2b326beeb49065fb71ebefb9e809/baseport/arm64/common/specific/a64_medblk.cpp) carries EPL-2.0 and a Nokia portions notice. | Modified read-only negotiation, checks and media flags. |
| Runtime | [GCCE glue](https://github.com/NeoSymbian/kernel/blob/6bbd51cbbd4b2b326beeb49065fb71ebefb9e809/kernel/eka/compsupp/gcce/drtaeabi.cpp) marked Apache-2.0. [GCC personality routine](https://github.com/gcc-mirror/gcc/blob/a05ea1e5ee0867191bb432a84c055be99dbdbc16/libstdc++-v3/libsupc++/eh_personality.cc) carries GPL-3.0-or-later WITH GCC-exception-3.1. | Source adaptation preserves the encoded LSDA type-table format. The exception is specific to its stated conditions. |
| Native tools and codecs | [FShell](https://github.com/NeoSymbian/fshell/tree/fba00b9c012f23bc005dcad9959e6df1186bc705/commands) and [imaging plugins](https://github.com/NeoSymbian/oss.FCL.sf.os.mmimaging/tree/dcc68da0bf7c10c664c864262d3213b5b30124c9/imaging/imagingplugins) | The inspected command and BMP/PNG implementation files carry EPL-1.0. The experiments add test clients and build adaptations. |
| Emulator reference | [QEMU licensing](https://github.com/NeoSymbian/neoqemu/blob/f9e2369a4bb108e430c965878ef695743afb9983/qemu/LICENSE) identifies GPL version 2 for the emulator as a whole. [ARM virt](https://github.com/NeoSymbian/neoqemu/blob/f9e2369a4bb108e430c965878ef695743afb9983/qemu/hw/arm/virt.c) states version 2 or later. | Reference only. The repeat runs used a separately installed QEMU 11.1.4. |

以上为逐文件来源核对摘要。上游实现、修改补丁、工具链、第三方资源及二进制均未随本批发布。 / Only source references and observations are published. Upstream implementations, patches, toolchains, resources and binaries remain excluded.
