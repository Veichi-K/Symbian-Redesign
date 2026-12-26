# Public release workflow / 持续公开发布流程

The public repository is a curated publication channel. The private engineering repository is the development system of record. Do not copy its full history or automatically publish every experiment.

1. **Technical acceptance:** verify the build configuration, fixed inputs, artifacts, actual tests, and limitations. An agent's self-report is not an acceptance.
2. **Provenance:** categorize original, upstream unchanged, upstream modified, historical source, OEM/proprietary, and uncertain origin. Verify every component's rights and required notices.
3. **Public review:** prepare a minimal allowlist of documents, code, tests, screenshots and evidence. Sanitize private paths, prompts, personal data, proprietary assets, raw device logs and non-redistributable dependencies.
4. **Reproducibility:** rerun safe public tests without private samples; record both historical and current results, and clearly state scope not verified. For binaries check source supply and applicable terms.
5. **Publication:** after maintainer authorization, commit the approved allowlist to a public branch with an actual publication date. Preserve historical milestone dates as historical dates. Verify by reading the published commit back.
6. **Recordkeeping:** update the public changelog, provenance ledger and roadmap; retain the private original and exact release identity.
7. **Upstream contributions:** defer until a real technical need exists and the maintainer has explicitly approved the relevant communication or PR.

中文：技术验收 → 来源/许可审核 → 生成公开白名单 → 复核 → 经负责人授权发布 → 读回确认 → 更新台账。对外沟通和 Fork 不自动执行。发布按成果性质区分，不因自研编译而假定原材料可自由分发。

## Candidate checklist / 候选清单模板

| Item | Historical date/ID | Origin & revision | Test result/limitations | License & notices | Public files and exclusions | Approval | Published commit |
|---|---|---|---|---|---|---|---|
| Example | TBD | TBD | TBD | TBD | TBD | Pending | TBD |

No published claim without a verifiable source or explicitly bounded evidence.

## License designation for new independent contributions

MITNC-1.0 (MIT + No Claude) is available only for newly authored independent components where all requisite rights and compatibility are verified and the component explicitly identifies the license. Existing grants and upstream notices remain in force. See the [license policy](../LICENSE.md).
