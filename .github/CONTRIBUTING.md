# Contributing / 贡献指南

Welcome to discussions about general-purpose Symbian modernization, reproducible builds and compatibility. This independent public repository is intended for curated research and reproducible accepted results.

## What to submit / 建议贡献
- Bug report with host platform, fixed source/release revision, minimal authorized input, exact expected/observed behavior and logs with private data removed.
- Independently written tooling, tests or documentation with stated provenance.
- Upstream-based patch only with exact original project, file-level licensing and explicit change description.

## Pull request checklist
- [ ] Clear scope and reason for change
- [ ] Original source, author/attribution, upstream commit and applicable licenses/permissions identified
- [ ] Tests actually run, expected result and failures/remaining limits documented
- [ ] No firmware, SDK, secrets, private files or unauthorized binary assets
- [ ] No misleading claims that a host check proves guest execution
- [ ] Public documentation and docs/CHANGELOG.md updated if accepted

Contributions are reviewed before merge. Do not assume one license applies to the entire repository; discuss the applicable license explicitly before including a new contribution. Submit only material you have the right to share.

中文：欢迎可复现、来源清晰的贡献。实际运行证据与静态分析分开记录，涉及第三方成果必须保留原许可证和署名。未经审核不合并、不公开来源不明材料。

## License designation for new independent contributions

MITNC-1.0 (MIT + No Claude) is available only for newly authored independent components where all requisite rights and compatibility are verified and the component explicitly identifies the license. Existing grants and upstream notices remain in force. See the [license policy](../LICENSE.md).
