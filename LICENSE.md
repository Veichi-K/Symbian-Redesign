# Licensing policy / 许可治理

Symbian-Redesign is a multi-origin research repository. Individual files or clearly identified components may be licensed separately. **No repository-wide license overrides third-party rights.** Standard license texts are in [LICENSES/](LICENSES/README.md).

## Classification and proposed policy / 分类与拟采用方案

| Material / 内容类别 | Policy / 处理方式 |
|---|---|
| Verified original, independently authored software | Proposed Apache-2.0; applies only once explicitly declared for that component by an authorized rightsholder |
| Original research documents, figures | Proposed CC BY 4.0, subject to rights review; do not automatically include screenshots or third-party images |
| Unmodified historical Symbian source | Preserve its actual file/component license (often EPL-1.0) and notices |
| Modified/derived historical source | Preserve source provenance and applicable obligations; use EPL-2.0 only if the relevant upstream terms permit and after specific review |
| NeoSymbian code | Honor the exact upstream file license and retain attribution; distinguish unchanged and modified files |
| QEMU/GCC and runtime material | Retain applicable upstream terms, including exceptions only where originally granted; do not relabel |
| OEM firmware, SDK, ROM images, fonts, icons, unclear source | Exclude until redistribution rights are verified |

## Current release / 当前首批

The first publication, commit [3719ff5f](https://github.com/Veichi-K/Symbian-Redesign/commit/3719ff5f620dcc28a60c76a3053aa1e4a3877b1e), includes research summaries, a historical screenshot and independent host-side validator source. This governance update prepares the Apache-2.0 and CC-BY-4.0 categories but does **not** retroactively grant a new license to an unreviewed file or make a blanket licensing assertion. The independent code/document license assignment awaits final explicit confirmation. See the root [provenance ledger](PROVENANCE.md).

The license texts in LICENSES are not declarations on behalf of upstream maintainers. All applicable original notices must be retained. Source-only publication and binary distribution have different obligations; binary releases require an explicit review of corresponding source availability and notices.

中文：先搭建许可制度，具体代码、文档或截图的许可另由相应权利人明确；不擅自统一全仓，不分发权利不明的历史材料。
