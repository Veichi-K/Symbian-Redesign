# Accepted-source provenance / 验收来源

Original acceptance: 2026-11-18, WB-SRC-008; independent Codex review. The public test harness excludes the private corpus-dependent class and the private project-root lookup. No implementation code is modified. All 11 original files below were matched against the acceptance certificate before publication. The historical acceptance certificate is retained privately.

| Original relative file | Original SHA-256 | Public version |
|---|---|---|
| `src/e32strict/__init__.py` | `cd551acec34f7fd9f1af1a9f27b5381f678db07368365802ea5e265bd72c835c` | Byte-for-byte input |
| `src/e32strict/__main__.py` | `e0930aeba5a3e2e2d94ca6c5fac4f72c0c4eb2be9bba283becf98e909091471c` | Byte-for-byte input |
| `src/e32strict/cli.py` | `b64b8bbead55736051b09cfb4c7841e8112283e02afcc2b1a01957d238088ba2` | Byte-for-byte input |
| `src/e32strict/crc.py` | `526bda7dd5b8b16f062cb45bb261fdd03fa036ff034551eccb405a529d11f1c7` | Byte-for-byte input |
| `src/e32strict/fields.py` | `2d3d71c847471f0abb9992dd3038df56f2c6df093fa9c43d12f1cd75ff2f276f` | Byte-for-byte input |
| `src/e32strict/profile.py` | `4322d65ef69bbf134fb52aa2dcb36ef2f3d82c79f3d8950694bffa110484c41d` | Byte-for-byte input |
| `src/e32strict/result.py` | `f8587f4e4f67ae09cde8033bc7070c1aba0f4db3bac7cb80798a733926b726ac` | Byte-for-byte input |
| `src/e32strict/validate.py` | `fe09b92cb2613c1d2651502ed010e1af779a86aefe210f256c691383dcf9a4b3` | Byte-for-byte input |
| `tests/fixtures/build.py` | `3002e8139e5b05ecda1bc9eebff2ab4efa984fc7f6bb01903ba13e719bd74ca3` | Byte-for-byte input |
| `tests/fixtures/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Byte-for-byte input |
| `tests/test_e32strict.py` | `d4797185d5847e2a0fd9fba74bbd92329b2f8900602856922840045ba45a8f18` | Synthetic-only adaptation |

Publication verification 2026-12-22: 19 synthetic cases passed on macOS with Python 3. The independent original test harness executed the same synthetic cases before removing corpus-specific code. No real corpus or device firmware is part of this public release.
