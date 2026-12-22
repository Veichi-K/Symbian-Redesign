"""e32strict 测试：P1-P5 逐项正反例 + 真实样本回归（对齐 Codex 独立复测）。"""
from __future__ import annotations

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, HERE)

from fixtures import build  # noqa: E402
from e32strict import ReasonCode, Status, validate_e32  # noqa: E402


class TestValid(unittest.TestCase):
    def test_valid_dll_with_imports(self):
        img = build.build_image(imports=[("prov", 0x1000AAA1, [0x10, 0x20])])
        r = validate_e32(img)
        self.assertEqual(r.status, Status.VALID, r.details)
        self.assertTrue(r.roundtrip_full_header_ok)

    def test_valid_no_imports(self):
        r = validate_e32(build.build_image(dll=True))
        self.assertEqual(r.status, Status.VALID, r.details)

    def test_valid_extended_header_184(self):
        img = build.build_image(imports=[("prov", 0x1000AAA1, [0x10])], header_extra=28)
        r = validate_e32(img)
        self.assertEqual(r.status, Status.VALID, r.details)
        self.assertEqual(r.header.header_size, 184)
        self.assertTrue(r.roundtrip_full_header_ok)


class TestP1(unittest.TestCase):
    def test_valid_code_reloc_zero_data_reloc_present(self):
        img = build.build_image(code_reloc=False, data_reloc=True)
        r = validate_e32(img)
        self.assertEqual(r.status, Status.VALID, r.details)

    def test_import_range_overlap_data(self):
        img = build.build_image(imports=[("prov", 0x1000AAA1, [0x10])],
                                corrupt={"import_range_overlap_data": True})
        r = validate_e32(img)
        self.assertEqual(r.status, Status.INVALID)
        self.assertIn(r.reason_code, (ReasonCode.IMPORT_RANGE, ReasonCode.SECTION_OVERLAP))


class TestP2(unittest.TestCase):
    def test_reloc_count_plus_1(self):
        r = validate_e32(build.build_image(corrupt={"reloc_count_plus_1": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.RELOC_COUNT_MISMATCH)

    def test_reloc_count_minus_1(self):
        r = validate_e32(build.build_image(corrupt={"reloc_count_minus_1": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.RELOC_COUNT_MISMATCH)


class TestP3(unittest.TestCase):
    def test_reloc_page_unaligned(self):
        r = validate_e32(build.build_image(corrupt={"reloc_page_unaligned": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.RELOC_PAGE)

    def test_reloc_bad_type(self):
        r = validate_e32(build.build_image(corrupt={"reloc_bad_type": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.RELOC_TYPE)

    def test_reloc_target_out_of_range(self):
        r = validate_e32(build.build_image(corrupt={"reloc_target_out_of_range": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.RELOC_TARGET)


class TestP4(unittest.TestCase):
    def test_import_slot_at_code_size(self):
        r = validate_e32(build.build_image(imports=[("prov", 0x1000AAA1, [0x10])],
                                           corrupt={"import_slot_at_code_size": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.IMPORT_SLOT)

    def test_import_slot_huge(self):
        r = validate_e32(build.build_image(imports=[("prov", 0x1000AAA1, [0x10])],
                                           corrupt={"import_slot_huge": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.IMPORT_SLOT)


class TestP5(unittest.TestCase):
    def test_bad_header_crc(self):
        r = validate_e32(build.build_image(corrupt={"bad_header_crc": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.HEADER_CRC)

    def test_bad_uid_crc(self):
        r = validate_e32(build.build_image(corrupt={"bad_uid_crc": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.UID_CRC)

    def test_extended_header_roundtrip_full(self):
        # 184 字节头：roundtrip 必须覆盖完整 184，而非仅 156
        img = build.build_image(imports=[("prov", 0x1000AAA1, [0x10])], header_extra=28)
        r = validate_e32(img)
        self.assertTrue(r.roundtrip_full_header_ok)
        # 翻转扩展头尾段某字节后 CRC 应失效（P5 完整头 CRC 覆盖尾段）
        bad = bytearray(img)
        bad[170] ^= 0xFF
        r2 = validate_e32(bytes(bad))
        self.assertNotEqual(r2.status, Status.VALID)


class TestUnsupported(unittest.TestCase):
    def test_compressed(self):
        r = validate_e32(build.build_image(corrupt={"compressed": True}))
        self.assertEqual(r.status, Status.UNSUPPORTED)
        self.assertEqual(r.reason_code, ReasonCode.UNSUPPORTED_COMPRESSED)

    def test_bad_uid1(self):
        r = validate_e32(build.build_image(corrupt={"bad_uid1": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.NOT_E32_UID1)

    def test_bad_signature(self):
        r = validate_e32(build.build_image(corrupt={"bad_signature": True}))
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.NOT_E32_SIGNATURE)

    def test_truncated(self):
        r = validate_e32(b"\x00" * 100)
        self.assertEqual(r.status, Status.INVALID)
        self.assertEqual(r.reason_code, ReasonCode.HEADER_TRUNCATED)


if __name__ == "__main__":
    unittest.main(verbosity=2)
