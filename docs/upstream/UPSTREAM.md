# Upstream relationships / 上游关系

Symbian-Redesign is an independent project and public research hub, not a GitHub fork of NeoSymbian. The existing internal development repository remains separate.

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
