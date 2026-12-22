"""E32 严格格式验证器（WB-SRC-008，P1-P5 落实）。

独立实现，不包装 WB-SRC-080/wb080base 的诊断 helper（其 EXCLUDES_HEADER/STRONG
是诊断标签，不是准入 PASS）。判据与 Codex CD-SRC-REVIEW-001 独立 oracle
（`复核E32边界.py`）同源，并对 Profile/扩展头做了显式区分。

支持范围（仅一个已证明 Profile，见 profile.py）：E32 V 头、未压缩、ELF 导入、
ARMv5、重定位类型 {1,2,3}、页对齐 4096。其余合法但未证明的格式 → UNSUPPORTED。

`VALID` 仅表示本验证器支持的离线 E32 格式约束成立，不是 EKA2 Loader 通过，
更不是二进制安全准入。
"""
from __future__ import annotations

import hashlib
import struct

from .crc import header_crc, uid_checksum
from .fields import full_header_roundtrip, parse_header_fields
from .profile import PROFILE_E32V_ARMv5_ELF, ValidationProfile
from .result import (FieldSummary, ReasonCode, Status, ValidationResult)

TOOL_VERSION = "1.0.0"

UID1_EXE = 0x1000007A
UID1_DLL = 0x10000079
EPOC = b"EPOC"
MIN_READABLE = 124  # 至少读到 iCpuIdentifier


def _u32(d: bytes, o: int) -> int:
    return struct.unpack_from("<I", d, o)[0]


def _i32(d: bytes, o: int) -> int:
    return struct.unpack_from("<i", d, o)[0]


def _u16(d: bytes, o: int) -> int:
    return struct.unpack_from("<H", d, o)[0]


def _fail(r: ValidationResult, status: Status, code: ReasonCode, off: int,
          size: int, field: str, details: str = "") -> ValidationResult:
    r.status = status
    r.reason_code = code
    r.offset = off
    r.size = size
    r.field_name = field
    r.details = details
    return r


def _fill_header(r: ValidationResult, data: bytes, co: int) -> None:
    vals = parse_header_fields(data, co)
    h = FieldSummary(
        uid1=vals["iUid1"], uid2=vals["iUid2"], uid3=vals["iUid3"],
        cpu=vals["iCpuIdentifier"], module_version=vals["iModuleVersion"],
        header_size=vals["iCodeOffset"], compression_type=vals["iCompressionType"],
        code_size=vals["iCodeSize"], data_size=vals["iDataSize"],
        bss_size=vals["iBssSize"], code_offset=vals["iCodeOffset"],
        data_offset=vals["iDataOffset"], import_offset=vals["iImportOffset"],
        code_reloc_offset=vals["iCodeRelocOffset"], data_reloc_offset=vals["iDataRelocOffset"],
        dll_ref_table_count=vals["iDllRefTableCount"],
    )
    flags = vals["iFlags"]
    h.header_variant = "V" if ((flags >> 24) & 0xF) == 2 and co >= 156 else "BASE/COMP"
    h.import_format = (flags >> 28) & 0xF
    r.header = h


def validate_e32(data: bytes, profile: ValidationProfile = PROFILE_E32V_ARMv5_ELF) -> ValidationResult:
    n = len(data)
    r = ValidationResult(
        status=Status.INVALID, sha256=hashlib.sha256(data).hexdigest(),
        profile=profile.name, input_size=n,
    )

    # ---- Phase A：身份 / Profile（能读的最小头）----
    if n < MIN_READABLE:
        return _fail(r, Status.INVALID, ReasonCode.HEADER_TRUNCATED, 0, n, "file", f"{n}<{MIN_READABLE}")

    uid1, uid2, uid3 = _u32(data, 0), _u32(data, 4), _u32(data, 8)
    if uid1 not in (UID1_EXE, UID1_DLL):
        return _fail(r, Status.INVALID, ReasonCode.NOT_E32_UID1, 0, 4, "iUid1", f"0x{uid1:08X}")
    if data[16:20] != EPOC:
        return _fail(r, Status.INVALID, ReasonCode.NOT_E32_SIGNATURE, 16, 4, "iSignature",
                     data[16:20].hex())

    flags = _u32(data, 44)
    comp = _u32(data, 28)
    cpu = _u16(data, 122)
    co = _u32(data, 100)

    if comp != 0:
        return _fail(r, Status.UNSUPPORTED, ReasonCode.UNSUPPORTED_COMPRESSED, 28, 4,
                     "iCompressionType", f"0x{comp:08X}")
    hvb = (flags >> 24) & 0xF
    if hvb not in profile.header_version_bits:
        return _fail(r, Status.UNSUPPORTED, ReasonCode.UNSUPPORTED_NON_V_HEADER, 44, 4,
                     "iFlags", f"header_version_bits={hvb}")
    import_fmt = (flags >> 28) & 0xF
    if import_fmt not in profile.allowed_import_formats:
        code = ReasonCode.UNSUPPORTED_PE2 if import_fmt == 2 else ReasonCode.UNSUPPORTED_NON_V_HEADER
        return _fail(r, Status.UNSUPPORTED, code, 44, 4, "iFlags", f"import_format={import_fmt}")
    if cpu not in profile.allowed_cpu:
        return _fail(r, Status.UNSUPPORTED, ReasonCode.UNSUPPORTED_CPU, 122, 2,
                     "iCpuIdentifier", f"0x{cpu:04X}")
    if co < profile.min_header_size:
        return _fail(r, Status.UNSUPPORTED, ReasonCode.UNSUPPORTED_SHORT_HEADER, 100, 4,
                     "iCodeOffset", f"{co}<{profile.min_header_size}")

    # ---- Phase B：结构 / 完整性（全部 INVALID）----
    cs = _i32(data, 48)
    ds = _i32(data, 52)
    do = _u32(data, 104)
    io = _u32(data, 108)

    if co > n:
        return _fail(r, Status.INVALID, ReasonCode.CODE_RANGE, 100, 4, "iCodeOffset", f"{co}>{n}")
    if cs <= 0 or cs > n - co:
        return _fail(r, Status.INVALID, ReasonCode.CODE_RANGE, 48, 4, "iCodeSize", f"cs={cs}")
    if ds < 0:
        return _fail(r, Status.INVALID, ReasonCode.DATA_RANGE, 52, 4, "iDataSize", f"ds={ds}")
    if ds > 0 and (do < co + cs or ds > n - do):
        return _fail(r, Status.INVALID, ReasonCode.DATA_RANGE, 104, 4, "iDataOffset",
                     f"do={do} co+cs={co + cs}")

    _fill_header(r, data, co)

    # P5：头部 CRC 与 UID checksum
    if _u32(data, 20) != header_crc(data, co):
        return _fail(r, Status.INVALID, ReasonCode.HEADER_CRC, 20, 4, "iHeaderCrc")
    if _u32(data, 12) != uid_checksum(uid1, uid2, uid3):
        return _fail(r, Status.INVALID, ReasonCode.UID_CRC, 12, 4, "iUidChecksum")

    # ---- 导入段（P1 边界 + P4 IAT 槽）----
    spans: list[tuple[str, int, int]] = []
    n_dll = _i32(data, 84)
    if io:
        res = _check_import(data, r, n, co, cs, ds)
        if res is not None:
            return res
        spans.append(("import", io, io + _i32(data, io)))

    # ---- 重定位段（P2 数量 + P3 页/类型/目标）----
    for field, size, label in ((112, cs, "code"), (116, ds, "data")):
        at = _u32(data, field)
        if not at:
            continue
        res = _check_reloc(data, r, n, at, size, label, profile)
        if res is not None:
            return res
        spans.append((f"reloc:{label}", at, at + 8 + _i32(data, at)))

    # ---- P1：段不交叉、不反向 ----
    spans.sort(key=lambda s: s[1])
    for a, b in zip(spans, spans[1:]):
        if a[2] > b[1]:
            return _fail(r, Status.INVALID, ReasonCode.SECTION_OVERLAP, b[1], b[2] - b[1],
                         f"{a[0]}/{b[0]}", f"{a[0]}[{a[1]},{a[2]}) 与 {b[0]}[{b[1]},{b[2]}) 交叉")

    # ---- P5：完整扩展头往返 ----
    r.roundtrip_full_header_ok = full_header_roundtrip(data, co)

    r.status = Status.VALID
    return r


def _check_import(data: bytes, r: ValidationResult, n: int, co: int, cs: int, ds: int):
    io = _u32(data, 108)
    sz = _i32(data, io)
    end = io + sz
    n_dll = _i32(data, 84)
    if sz < 4 or end > n or io < co + cs + ds or n_dll < 0:
        return _fail(r, Status.INVALID, ReasonCode.IMPORT_RANGE, io, 4, "iImportOffset",
                     f"sz={sz} io={io} co+cs+ds={co + cs + ds} n_dll={n_dll}")
    p = io + 4
    slots = 0
    for i in range(n_dll):
        if p + 8 > end:
            return _fail(r, Status.INVALID, ReasonCode.IMPORT_BLOCK, p, 8, f"import_block[{i}]")
        name_off, nimp = struct.unpack_from("<Ii", data, p)
        p += 8
        if nimp < 0 or nimp > (end - p) // 4:
            return _fail(r, Status.INVALID, ReasonCode.IMPORT_COUNT, p - 8, 4,
                         f"import_block[{i}].iNumberOfImports", f"nimp={nimp}")
        for j in range(nimp):
            slot = _u32(data, p)
            p += 4
            slots += 1
            if slot % 4 != 0 or slot > cs - 4:  # P4：IAT 槽 4 对齐且不越代码段
                return _fail(r, Status.INVALID, ReasonCode.IMPORT_SLOT, p - 4, 4,
                             f"import_block[{i}].slot[{j}]",
                             f"slot={slot} 需 4 对齐且 <=cs-4({cs - 4})")
        if not (io + name_off >= io + 4 and io + name_off < end
                and data.find(b"\x00", io + name_off, end) >= 0):
            return _fail(r, Status.INVALID, ReasonCode.IMPORT_NAME, io + name_off, 1,
                         f"import_block[{i}].iOffsetOfDllName", f"name_off={name_off}")
    r.import_blocks = n_dll
    r.import_slots = slots
    return None


def _check_reloc(data: bytes, r: ValidationResult, n: int, at: int, size: int,
                 label: str, profile: ValidationProfile):
    if at + 8 > n:
        return _fail(r, Status.INVALID, ReasonCode.RELOC_HEADER, at, 8, f"reloc:{label}")
    sz = _i32(data, at)
    count = _i32(data, at + 4)
    end = at + 8 + sz
    if sz < 0 or sz % 4 != 0 or count < 0 or end > n:
        return _fail(r, Status.INVALID, ReasonCode.RELOC_RANGE, at, 4, f"reloc:{label}.iSize",
                     f"sz={sz} count={count}")
    p = at + 8
    live = 0
    unaligned_pages = 0
    while p < end:
        if p + 8 > end:
            return _fail(r, Status.INVALID, ReasonCode.RELOC_BLOCK, p, 8, f"reloc:{label}.block")
        page, blk = struct.unpack_from("<II", data, p)
        if page % profile.page_alignment != 0:  # P3
            unaligned_pages += 1
            return _fail(r, Status.INVALID, ReasonCode.RELOC_PAGE, p, 4, f"reloc:{label}.iPageOffset",
                         f"page={page} 非 {profile.page_alignment} 对齐")
        if blk < 8 or blk % 4 != 0 or blk > end - p:
            return _fail(r, Status.INVALID, ReasonCode.RELOC_BLOCK_SIZE, p + 4, 4,
                         f"reloc:{label}.iBlockSize", f"blk={blk}")
        for a in range(p + 8, p + blk, 2):
            v = _u16(data, a)
            if not v:
                continue
            live += 1
            t = v >> 12
            off = page + (v & 0xFFF)
            if t not in profile.allowed_reloc_types:  # P3
                return _fail(r, Status.INVALID, ReasonCode.RELOC_TYPE, a, 2,
                             f"reloc:{label}.entry", f"type={t} 非 {sorted(profile.allowed_reloc_types)}")
            if off % 4 != 0 or off > size - 4:  # P3
                return _fail(r, Status.INVALID, ReasonCode.RELOC_TARGET, a, 2,
                             f"reloc:{label}.entry", f"off={off} size-4={size - 4}")
        p += blk
    if live != count:  # P2
        return _fail(r, Status.INVALID, ReasonCode.RELOC_COUNT_MISMATCH, at + 4, 4,
                     f"reloc:{label}.iNumberOfRelocs", f"declared={count} live={live}")
    r.reloc_sections.append({"section": label, "declared": count, "live": live,
                             "bytes": sz, "unaligned_pages": unaligned_pages})
    return None
