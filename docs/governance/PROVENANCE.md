# Provenance ledger / 来源台账

Publication is organized by provenance, not by build success alone.

| Public material | Origin | Verification | License status |
|---|---|---|---|
| `docs/devlog/2026-10-22-SR-013.md` through `2026-10-29-SR-046.md` | Curated summaries of independent historical ARM32 work using historical Symbian/QEMU references | Original report SHA-256 values and scope in each record | Original listed text, CC BY 4.0; third-party rights excluded |
| `independent/e32-tooling/e32strict/` | Independently implemented Python E32 checker; WB-SRC-008 accepted 2026-11-18, source format facts verified against historical E32 layout | Original-source SHA-256 ledger, 19 synthetic tests on 2026-12-22; original 141-image corpus not supplied | Apache-2.0 for listed verified independent code and tests |
| `independent/cone-demo/sr046-native-cone.png` | Historical capture of own test program in real ARM QEMU guest; original S60-Reborn title | Screenshot identity documented in SR-046 | Published evidence; screenshot/font/other possible third-party rights not granted under CC BY 4.0 text license |
| `README.md`, `docs/upstream/SOURCES.md`, `docs/`, governance files | Project-authored curated documentation; links to separately owned third-party resources | Reviewed for references and boundaries | CC BY 4.0 for listed project-authored text |
| `LICENSES/*.txt` | Standard license text copies, pinned SPDX source | Canonical origins in LICENSES/README.md | Reference texts; not project-specific grants |
| `docs/upstream/UPSTREAMS.lock.tsv` | Verified upstream public commit references | Commit identities checked | Metadata only; not source archive or complete build lock |

Effective grants and explicit exclusions: [LICENSE-GRANTS.md](../../LICENSES/LICENSE-GRANTS.md).

Component-specific ledger: [E32 validator provenance](../../independent/e32-tooling/e32strict/PROVENANCE.md).

## For future releases / 后续登记要求

Each new asset should record: original module/author, historical task/date, source or reproducible recipe, original hash and release hash, upstream URL and fixed revision, modification summary, license identifier and retained notices, actual verification result, remaining limitations, public/private decision, and release commit. For downstream/derived files, include source availability and any required corresponding source information.

Never publish internal agent prompts, personal paths, recordings, private corpora, device identifiers, secrets or third-party binaries without authorization. Own compilation alone does not establish ownership of the input code.

## 2026-12-22 · 独立工具 / Independent tools

[SR-032, SR-033 and SR-068](../devlog/2026-11-11-host-tools.md) record original host-side measurements, acceptance hashes and December checks. The source and inputs remain excluded. The [license register](../../LICENSES/LICENSE-GRANTS.md) is unchanged.

本次只公布独立工具的验收摘要和测试事实。新增日志未列入已有授权，工具源码及输入未随附。

## 2026-12-22 · 上游路线 / Upstream-based experiments

[Guest measurements](../devlog/2026-12-22-guest-results.md) distinguish eight new runs from eight archived observations. [Component sources](../upstream/UPSTREAM.md) identify original authorship boundaries and adaptations. Images, raw captures, programs, patches and test data are excluded. Neither new development record is listed in the existing license grants.

两篇新日志只发布研究事实。上游实现与本项目改动分别登记，原始数据与代码不随附。已有软件及文字授权范围不变。

### BAFL 增补 / BAFL supplement

The [same-day supplement](../devlog/2026-12-22-guest-results.md) reports an additional read-only run on image B. It distinguishes an existing ROM resource from a synthetic resource compiled for the test. Neither resource nor the test program is distributed.

增补只列实测事实与哈希，区分 ROM 既有资源与自建测试资源，未增加授权。

## 2026-12-22 · Four historical independent source components

The maintainer separately approved Apache-2.0 for four verified source files. Original GPT-Codex contributions and the 2026-11-11 review are recorded by task identifier. Their original and released SHA-256 values are identical. They are organized in the [results catalogue](../../results/) with specific test scope and limitations. Original inputs, private acceptance records, newer guest binaries and other candidate materials are not distributed.

## 2026-12-23 · Native guest observations

The [six module tables](../../results/README.md) and [review notes](../devlog/2026-12-23-native-apps.md) publish original measurements. The clients used the [fixed build and kernel](../upstream/UPSTREAMS.lock.tsv). Input capability work was based on [virtio_input.cpp](https://github.com/NeoSymbian/kernel/blob/6bbd51cbbd4b2b326beeb49065fb71ebefb9e809/baseport/arm64/virt_assp/virtio_input.cpp). Local service observations used a diagnostic variant of [NeoNet](https://github.com/NeoSymbian/neohw/blob/360e3efa3c939a47a8c6137e63fb60ce1a0aaf56/symbian/neonet/src/lib.rs). Both source files carry Apache-2.0 identifiers. Neither the source nor the changes are included here. The [existing grants](../../LICENSES/LICENSE-GRANTS.md) are unchanged.

## 2026-12-24 · Bounded text and process probes

The [integration review](../devlog/2026-12-24-integration.md) and four tables contain measurements and technical notes. The [fixed upstream set](../upstream/UPSTREAMS.lock.tsv) supplies the build and kernel baseline. One input image incorporates the previously described virtio input adaptation. The Rust build used the target configuration and cached core and compiler builtins associated with [neohw](https://github.com/NeoSymbian/neohw/tree/360e3efa3c939a47a8c6137e63fb60ce1a0aaf56). No new redistribution grant covers these programs, fonts, inputs or test tooling.

本次仅发布测量事实和技术说明。相关程序、字形、输入和工具未增加分发授权。

## 2026-12-24 · File reads, launchers and host layout

The [review](../devlog/2026-12-24-file-service.md) reports project measurements on the [pinned build and kernel](../upstream/UPSTREAMS.lock.tsv), including the input variant described above. The queue bound comes from the fixed [message queue interface](https://github.com/NeoSymbian/kernel/blob/6bbd51cbbd4b2b326beeb49065fb71ebefb9e809/kernel/eka/include/e32msgqueue.h). The separate input fixture measures a proposed event format. The [license grants](../../LICENSES/LICENSE-GRANTS.md) are unchanged.

本次仅发布项目测量事实与研究说明。运行环境依赖 NeoSymbian，宿主事件格式为独立夹具。未发布程序、上游材料、日志、位图、字形、磁盘或固件，未扩展许可范围。

## 2026-12-24 · Independent worker measurements

The [worker review](../devlog/2026-12-24-independent-workers.md) describes project experiments on the [pinned NeoSymbian environment](../upstream/UPSTREAMS.lock.tsv) and the previously documented input adaptation. The new tables contain observations and hashes. The [existing grants](../../LICENSES/LICENSE-GRANTS.md) are unchanged.

新增内容限项目自有测量与说明。上游平台、原生接口及工具链保留原有归属。未新增源码、字形、图片样本、原始串口、磁盘或固件分发。

## 2026-12-24 · Directory and service observations

[Directory selection](../devlog/2026-12-24-directory-selection.md) records project-owned observations over the [existing platform](../upstream/UPSTREAMS.lock.tsv). The release adds measured facts and explanatory text. No new grants, binaries, sources, raw logs, images or firmware are included.

本次记录项目实验测量与说明。系统、接口及工具链沿用上游归属，不新增授权或分发源码、二进制、原始日志、镜像与固件。

## 2026-12-25 · File selection and worker sessions

[Reviewed observations](../devlog/2026-12-25-document-sessions.md) and [three tables](../../results/README.md) record the project's measurements on the [existing upstream platform](../upstream/UPSTREAMS.lock.tsv). The identifiers describe the tested inputs. The [existing grants](../../LICENSES/LICENSE-GRANTS.md) are unchanged. This update distributes no guest source, firmware, binaries, images, fonts or raw traces.

本次发布项目实测事实与研究说明。上游平台及工具归属保持不变。哈希用于标识测试输入，许可范围不变，未发布客体源码、固件、二进制、镜像、字形或原始日志。

## 2026-12-25 · File handoff and settings

[Reviewed observations](../devlog/2026-12-25-file-handoff.md) and [three tables](../../results/README.md) record the project's measurements on the [existing upstream platform](../upstream/UPSTREAMS.lock.tsv). The identifiers describe the tested inputs. The [existing grants](../../LICENSES/LICENSE-GRANTS.md) are unchanged. This update distributes no guest source, firmware, binaries, images, fonts or raw traces.

本次发布项目实测事实与研究说明。上游平台及工具归属保持不变。哈希用于标识测试输入，许可范围不变，未发布客体源码、固件、二进制、镜像、字形或原始日志。

## 2026-12-25 · Image handoff and restart

[Project observations](../devlog/2026-12-25-image-handoff-and-restart.md) and [four tables](../../results/README.md) describe measurements on the [existing NeoSymbian platform](../upstream/UPSTREAMS.lock.tsv), including a comparison of two derivative kernels. The [existing grants](../../LICENSES/LICENSE-GRANTS.md) are unchanged.

本次仅发布项目实测事实与研究说明，包括两个 NeoSymbian 衍生内核的对照。测试输入以摘要标识。授权范围不变，未发布客体源码、二进制、固件、镜像或原始日志。

## 2026-12-26 · Viewer lifecycle measurements

The [study](../devlog/2026-12-26-image-and-document-session.md) and [two tables](../../results/README.md) report project observations on the [existing platform](../upstream/UPSTREAMS.lock.tsv). The [existing grants](../../LICENSES/LICENSE-GRANTS.md) are unchanged.

本次增量仅含项目研究说明与测量事实。保留现有平台和工具归属，未发布源代码、测试素材、固件、二进制、磁盘或原始日志。

### 2026-12-26 · Selection measurements / 选读实测

The [report](../devlog/2026-12-26-document-selection.md) summarizes measurements from generated fixtures on the [existing platform](../upstream/UPSTREAMS.lock.tsv). The tables contain counts and observations only. No source, binaries, fonts, firmware or raw traces are included in this update. [License terms](../../LICENSE.md) remain unchanged.

本次新增自造样本的脱敏统计及观测说明。底层平台沿用既有来源和许可，未新增授权。
