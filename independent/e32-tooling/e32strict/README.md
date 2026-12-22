# E32 strict-format validator / E32 严格格式验证器

**Historical accepted result: WB-SRC-008, 2026-11-18 (UTC+08:00).** Developed with WorkBuddy; independently reviewed and accepted with OpenAI Codex. This is a host-side Python tool, not a Symbian loader or an OS runtime. It does not execute images.

- E32 Header V, ARMv5 (CPU 0x2001), uncompressed, ELF imports.
- Header CRC and UID checksum; full header byte roundtrip, including opaque extension bytes.
- Section, import table and relocation bounds; explicit VALID / INVALID / UNSUPPORTED outcomes. An unsupported format is not treated as valid.
- Historical acceptance: 20 tests passed; locked 141-image corpus: 104 valid, 35 invalid, 2 unsupported. This corpus is not distributed, so these counts are historical evidence rather than a reproducible public corpus run.
- Public synthetic subset: 19 tests, independently rerun on 2026-12-22, all passed. The original real-sample test and private corpus manifest are omitted. The eight implementation files and synthetic fixture files are unmodified from the accepted archive.

## Usage / 使用

Python 3.10+; standard library only. From this directory:

```sh
PYTHONPATH=src python3 -B -m e32strict --help
PYTHONPATH=src python3 -B -m e32strict --json validate path/to/your-image.dll
python3 -B tests/test_e32strict.py
```

PowerShell: `$env:PYTHONPATH = "src"` before running the CLI. Provide only images you have permission to inspect. CLI return codes: 0 all valid, 1 rejected/unsupported, 2 argument/input error. This historical implementation is a research tool with a deliberately narrow profile; do not infer general ABI compatibility or all possible corruptions from its results.

## Provenance / 来源

Independent Python implementation; format field layout was checked against the historical Symbian E32ImageHeaderV and CRC behavior against independently tested format calculations. See [SOURCES](../../../docs/upstream/SOURCES.md). No upstream source files, ROM images, SDK or proprietary sample corpus are included. The original acceptance report and private file paths are retained in the internal archive; original file hashes are recorded in [PROVENANCE.md](PROVENANCE.md).

See the repository's [licensing note](../../../LICENSE.md) for current publication status.

## License / 许可

The eleven Python implementation and public synthetic test files listed in [LICENSE-GRANTS.md](../../../LICENSES/LICENSE-GRANTS.md) are licensed under [Apache-2.0](LICENSE). The project-authored README and provenance text are CC BY 4.0. See [NOTICE](NOTICE). No sample corpus, upstream source, ROM or firmware is licensed by this declaration.
