# Changelog / 变更日志

## 2026-12-24 — Independent workers and input

[Four measurement tables](devlog/2026-12-24-independent-workers.md) cover input, file reads, conversion, image decoding and application launches. Three incomplete runs remain excluded.

新增跨进程文件及图像服务、输入桥和统一主页的测量结果。三组未通过记录单列原因。

## 2026-12-24 — Read-only file and application tests

[Seven guest observations and one host layout study](devlog/2026-12-24-file-service.md) cover document recovery, normal image cleanup and local file requests. Cross-process file service remains unverified.

新增七组客体记录和一项宿主布局研究。双进程文件服务仍待通过。

## 2026-12-24 — Character and process integration

[Published nine observations](devlog/2026-12-24-integration.md) with separate original and replay verdicts for the held-key experiment. No additional code or firmware was distributed.

增加四个模块的测量表，说明独立程序、重放修正与共享页边界。

## 2026-12-23 — Native guest measurements

Published [19 observations across six modules](../results/) and the [review method](devlog/2026-12-23-native-apps.md). The release separates successful paths, expected refusals and unverified capabilities. No new software or images were released.

新增六个模块的测量表与复核记录，区分正常路径、预期拒绝和未验范围。未新增源码或镜像。

## 2026-12-22 — Initial curated research publication

- Added bilingual [development history](HISTORY.md), [architecture](ARCHITECTURE.md) and [roadmap](ROADMAP.md).
- Published four retrospective development records, the historical native CONE screenshot, and an accepted E32 strict-format validator source snapshot with synthetic tests.
- Checked all original source hashes against the historical acceptance certificate; reran 19 synthetic cases successfully.
- Retained private materials and excluded proprietary images, SDK, corpus and internal logs.
- Not a system distribution or stable release.

Historical dates in development records identify the underlying research, not the dates of public Git commits.

## 2026-12-22 — Governance setup

- Added component-level license policy and standard text library; candidate assignments remain explicit-review decisions.
- Added upstream revision references, provenance ledger, acknowledgements and contribution/security/disclaimer guidance.
- Documented the private-to-public release workflow; no upstream fork or outreach was performed.

## 2026-12-22 — Explicit independent-material license grants

- Approved Apache-2.0 for the eleven listed E32 validator code/test files and CC BY 4.0 for the specified original textual documentation.
- Added the exact scope, component LICENSE/NOTICE and attribution guidance. No source bytes or historic screenshot changed; upstream, third-party material, firmware and unlisted files are excluded.

## 2026-12-22 — 独立工具复核 / Independent tools

- 公开 [11 月工具的历史摘要与复核边界](devlog/2026-11-11-host-tools.md)。重跑公开 E32 测试，19 项通过。
- Published [historical tool measurements and a layout limitation](devlog/2026-11-11-host-tools.md). All 19 public E32 tests passed again.

## 2026-12-22 — 虚拟机验证 / Guest verification

- [八项复跑与八组历史观测](devlog/2026-12-22-guest-results.md)分列两个镜像，记录只读限制及服务失败。
- Published [eight repeat runs and eight archived observations](devlog/2026-12-22-guest-results.md) with image and disk identities, service failures and [component provenance](upstream/UPSTREAM.md). No code or system images were added.

## 2026-12-22 — BAFL 只读增补 / Additional BAFL run

- 在首批八次复跑后，补记签名、数值、压缩 Unicode 和缺失相对 ID 的真实读回。
- Added a [separate guest run](devlog/2026-12-22-guest-results.md) for resource signatures, numeric fields, compressed Unicode and a missing relative ID.

## 2026-12-24 · Directory selection / 目录选择

[Guest observations](devlog/2026-12-24-directory-selection.md) cover file selection, pending navigation, application recovery and service checks. Added four tables of measurements.

新增四份测量表，记录真实目录选择、待决导航、应用恢复与服务校验。

## 2026-12-25 · Document sessions / 文档会话

[File selection and worker sessions](devlog/2026-12-25-document-sessions.md) adds three tables covering 12 accepted runs. The home view and the two-generation service were tested separately.

新增三份测量表，覆盖 12 组通过复核的运行。主页选择与两代服务分别验证。

## 2026-12-25 · File handoff and settings / 文件交接与配置服务

[Eight guest runs](devlog/2026-12-25-file-handoff.md) cover opening a selected file, restoring its location, normal worker exits and a separate same-boot settings check.

新增八组客体测量，覆盖打开所选文件、返回原位置、工作进程正常退出及单独的同次启动配置读回。

## 2026-12-25 · Settings across boots / 跨启动配置

[Ten observations](devlog/2026-12-25-image-handoff-and-restart.md) cover settings after a normal host exit, read-only block I/O, normal worker exits and separate viewer paths.

十组观测覆盖宿主正常退出后的配置读回、只读块设备、工作进程正常退出和独立查看器路径。

## 2026-12-26 · Image and document session / 同次启动图文会话

[Four read-only runs](devlog/2026-12-26-image-and-document-session.md) cover the image service, recovery from a damaged file, document selection and one combined session.

四次只读实测覆盖图像服务、损坏文件报错后恢复、文档选择与同次启动切换。

## 2026-12-26 · Reader selection / 文档选择

[Five completed runs](devlog/2026-12-26-document-selection.md) include image recovery, two combined builds and a two-page document list that marks unavailable entries.

五次完成的只读实测覆盖图片报错后恢复、两个版本的图文联测和跨页文档选择。
