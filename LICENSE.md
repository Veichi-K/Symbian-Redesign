# Licensing policy / 许可治理

Symbian Rebuild (formerly Symbian-Redesign) is a multi-origin research repository. Individual files or clearly identified components may be licensed separately. **No repository-wide license overrides third-party rights.** Standard license texts are in [LICENSES/](LICENSES/README.md).

## Classification and active policy / 分类与现行方案

| Material / 内容类别 | Policy / 处理方式 |
|---|---|
| Verified original, independently authored software | Apache-2.0 for the explicitly listed E32 implementation and public tests; future components require separate declaration |
| Original research documents, figures | CC BY 4.0 for the listed original text only; screenshots and third-party images excluded |
| Unmodified historical Symbian source | Preserve its actual file/component license (often EPL-1.0) and notices |
| Modified/derived historical source | Preserve source provenance and applicable obligations; use EPL-2.0 only if the relevant upstream terms permit and after specific review |
| NeoSymbian code | Honor the exact upstream file license and retain attribution; distinguish unchanged and modified files |
| QEMU/GCC and runtime material | Retain applicable upstream terms, including exceptions only where originally granted; do not relabel |
| OEM firmware, SDK, ROM images, fonts, icons, unclear source | Exclude until redistribution rights are verified |

## Current release / 当前首批

The first publication, commit [3719ff5f](https://github.com/Veichi-K/Symbian-rebuild/commit/3719ff5f620dcc28a60c76a3053aa1e4a3877b1e), includes research summaries, a historical screenshot and independent host-side validator source. On 2026-12-22, the project maintainer approved explicit license grants for the independent E32 software and original text, to the extent of rights held or controlled by the project. The exact scope is the [license register](LICENSES/LICENSE-GRANTS.md), not the whole repository. See the [provenance ledger](docs/governance/PROVENANCE.md).

The license texts in LICENSES are not declarations on behalf of upstream maintainers. All applicable original notices must be retained. Source-only publication and binary distribution have different obligations; binary releases require an explicit review of corresponding source availability and notices.

中文：负责人已确认仅对清单内 E32 自研软件授予 Apache-2.0、自研文字授予 CC BY 4.0。截图、上游代码、固件、SDK 和来源不清材料不在此授权范围；后续新增成果仍逐项核实和明确许可。

## MITNC-1.0 (MIT + No Claude) / 2026-12-26 新增许可

The maintainer approved [MITNC-1.0](LICENSES/MITNC-1.0.txt) for future independently authored components whose applicable rights are controlled by the project and whose specific license designation is recorded. It does not change prior grants, upstream licenses, or restrictions on publication. The custom license is source-available, not OSI-approved open source. See the [license register](LICENSES/LICENSE-GRANTS.md).

中文：仅在新增独立自研成果权利明确且逐项声明时适用 MITNC-1.0（No Claude）。原 Apache-2.0、CC BY 4.0、EPL、GPL 等许可和上游义务不变；未理清权利材料不得据此公开。
