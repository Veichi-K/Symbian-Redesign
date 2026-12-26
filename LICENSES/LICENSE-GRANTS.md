# Active license grants / 已生效许可范围

Effective 2026-12-22, the maintainer of Symbian Rebuild (formerly Symbian-Redesign; Veichi-K) approves the following public licensing designations for the project's own contributions, to the extent it holds or controls the applicable rights. No exclusive or third-party rights are regranted, and this is not a blanket license for the repository.

## Apache-2.0 — independent software

Copyright 2026 the Symbian-Redesign contributors. Licensed under the [Apache License, Version 2.0](Apache-2.0.txt). The grant applies to these eleven Python source/test files as released in the current public E32 component:

- `independent/e32-tooling/e32strict/src/e32strict/__init__.py`
- `independent/e32-tooling/e32strict/src/e32strict/__main__.py`
- `independent/e32-tooling/e32strict/src/e32strict/cli.py`
- `independent/e32-tooling/e32strict/src/e32strict/crc.py`
- `independent/e32-tooling/e32strict/src/e32strict/fields.py`
- `independent/e32-tooling/e32strict/src/e32strict/profile.py`
- `independent/e32-tooling/e32strict/src/e32strict/result.py`
- `independent/e32-tooling/e32strict/src/e32strict/validate.py`
- `independent/e32-tooling/e32strict/tests/fixtures/__init__.py`
- `independent/e32-tooling/e32strict/tests/fixtures/build.py`
- `independent/e32-tooling/e32strict/tests/test_e32strict.py` (public synthetic-only adaptation)

See the component [LICENSE](../independent/e32-tooling/e32strict/LICENSE), [NOTICE](../independent/e32-tooling/e32strict/NOTICE) and [provenance](../independent/e32-tooling/e32strict/PROVENANCE.md). Original technical source bytes remain intact.

## Apache-2.0 — four additional independent historical source files

Effective 2026-12-22, explicitly approved by the maintainer. Copyright 2026 the Symbian-Redesign contributors; original implementation and historical acceptance recorded as GPT-Codex contributions. The [Apache License, Version 2.0](Apache-2.0.txt) applies **only** to these four source files in addition to the eleven E32 checker files above. Source bytes are preserved. This does not license historical inputs, third-party material, other candidate paths or new documentation.

| File | Original and released SHA-256 |
|---|---|
| [results/system-reconstruction/boot-kernel/serial-text/serial_text.py](../results/system-reconstruction/boot-kernel/serial-text/serial_text.py) | `799d437e65004fca6d539a79a0d04d415c120a7ec4d2f6a579f1f9387cf35f4e` |
| [results/system-reconstruction/storage-filesystem/fat16-readback/fat16_readback.py](../results/system-reconstruction/storage-filesystem/fat16-readback/fat16_readback.py) | `ee5e21f6795fb91cb6b6c7861746c0fc0416be9f97b33233f8db1913315afc5a` |
| [results/system-reconstruction/loader-runtime/e32-relocation/e32_relocation.py](../results/system-reconstruction/loader-runtime/e32-relocation/e32_relocation.py) | `37e2732a31647eacb90141c6c4d66fc899d25725246ccf3982ad7ccaa216c24b` |
| [results/system-reconstruction/graphics-windowing/bridge-abi/graphics_bridge.h](../results/system-reconstruction/graphics-windowing/bridge-abi/graphics_bridge.h) | `d53a75a978504099141d190f55c0ac6fb7303915a222496cd5597cbaec9845b9` |

## CC BY 4.0 — original textual documentation

The following project-authored textual content is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/), with [legal code](CC-BY-4.0.txt). Recommended attribution: “Symbian-Redesign contributors (Veichi-K), [Symbian-Redesign](https://github.com/Veichi-K/Symbian-rebuild), CC BY 4.0”; indicate modifications and retain prior attribution as applicable.

- `README.md`, `docs/upstream/SOURCES.md`, `docs/CHANGELOG.md`, `LICENSE.md`, `LICENSES/LICENSE-GRANTS.md`
- `docs/upstream/UPSTREAM.md`, `docs/governance/PROVENANCE.md`, `docs/governance/ACKNOWLEDGEMENTS.md`, `NOTICE`, `.github/CONTRIBUTING.md`, `.github/SECURITY.md`, `docs/governance/DISCLAIMER.md`
- `LICENSES/README.md` (project-authored explanatory text only)
- `docs/HISTORY.md`, `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, `docs/PUBLICATION.md`
- `docs/devlog/2026-10-22-SR-013.md`, `docs/devlog/2026-10-25-SR-026.md`, `docs/devlog/2026-10-26-SR-027.md`, `docs/devlog/2026-10-29-SR-046.md`
- `independent/e32-tooling/e32strict/README.md`, `independent/e32-tooling/e32strict/PROVENANCE.md`, and project-authored component `NOTICE`

Path-only relocation on 2026-12-22: the listed documentation paths have been updated to match the reorganized repository. Existing grants and exclusions are unchanged; the relocation does not extend them to new material.

Language split on 2026-12-22: the previously listed README's Chinese text is presented in `docs/README.zh-CN.md` and the English text remains in `README.md`. Existing grants follow the same previously authorized text; this presentation change does not extend the grants to new materials or screenshots.

## Exclusions / 排除范围

The CC BY grant is text-only. The historical screenshot `independent/cone-demo/sr046-native-cone.png`, third-party materials, trademarks, fonts, archived Symbian source, NeoSymbian and other upstream code, firmware, SDK, ROM images, third-party license texts and any unlisted files do not acquire either license by this declaration. Applicable third-party terms remain unchanged. Future components require a separate scope declaration.

中文：2026-12-22 由项目负责人确认生效。独立 E32 工具及公开测试使用 Apache-2.0；上述文件中的项目自研文字使用 CC BY 4.0。截图、上游及第三方材料、固件、SDK 和未列文件不在此次许可范围。保留真实原始来源和署名。

## MITNC-1.0 — policy for future independent contributions

On 2026-12-26 the maintainer selected [MITNC-1.0 (MIT + No Claude)](MITNC-1.0.txt) for future independently authored components under the project's full control, with explicit per-file or component designation and license compatibility review. No existing file or prior grant is re-licensed by this policy. The source-available license does not override upstream obligations. Existing grants listed above remain effective on their original terms.

中文：2026-12-26 负责人确认 MITNC-1.0 用于后续权利明确、逐项标注的新增独立自研组件；不对现有文件追溯改许可或叠加冲突条款。
