"""合成 E32 映像构造器（测试夹具，非解析器）。

构造符合 E32 V 头、ELF 导入、ARMv5 语义的合法映像，并计算真实头部 CRC 与 UID
checksum（对齐原生算法），供 P1-P5 正/反例测试。字段语义对齐 WB-SR-080 实测：
导入段 iSize 含 4B 头、重定位段 iSize 不含 8B 头、iNumberOfRelocs==非零条目数、
导入条目是 4 对齐的 IAT 槽偏移（非 ordinal）。
"""
from __future__ import annotations

import binascii
import struct

HEADER_SIZE = 156
SIG = b"EPOC"
UID1_DLL = 0x10000079
UID1_EXE = 0x1000007A
UID2_SHARED = 0x1000008D
BRACE = 0x000A0000
FLAGS_DLL = 0x12000029   # is_dll、import_format=1(ELF)、header_version=2
FLAGS_EXE = 0x12000028
KIMAGE_CRC_INITIALISER = 0xC90FDAA2


def align4(n: int) -> int:
    return (n + 3) & ~3


def uid_checksum(uid1: int, uid2: int, uid3: int) -> int:
    block = struct.pack("<3I", uid1, uid2, uid3)
    even = binascii.crc_hqx(block[0::2], 0)
    odd = binascii.crc_hqx(block[1::2], 0)
    return ((odd << 16) | even) & 0xFFFFFFFF


def header_crc(hdr: bytes) -> int:
    h = bytearray(hdr)
    struct.pack_into("<I", h, 20, KIMAGE_CRC_INITIALISER)
    return (binascii.crc32(bytes(h), 0xFFFFFFFF) ^ 0xFFFFFFFF) & 0xFFFFFFFF


def build_import_section(imports: list[tuple[str, int, list[int]]]) -> bytes:
    """imports: [(base, uid3, [slot_offsets...])]。iSize 含 4 字节头。"""
    blocks = bytearray()
    strtab = bytearray()
    header_len = 4 + sum(8 + 4 * len(s) for _, _, s in imports)
    for base, uid3, slots in imports:
        off = header_len + len(strtab)
        blocks += struct.pack("<Ii", off, len(slots))
        if slots:
            blocks += struct.pack(f"<{len(slots)}I", *slots)
        strtab += f"{base}{{{BRACE:08x}}}[{uid3:08x}].dll".encode("ascii") + b"\x00"
    payload = bytes(blocks) + bytes(strtab)
    total = 4 + len(payload)
    aligned = align4(total)
    payload += b"\x00" * (aligned - total)
    return struct.pack("<i", aligned) + payload


def build_reloc_section(blocks: list[tuple[int, list[int]]]) -> bytes:
    """blocks: [(page_offset, [entry...])]。iSize 不含 8 字节头；count=非零条目。"""
    body = bytearray()
    count = 0
    for page_off, entries in blocks:
        n = len(entries)
        pad = (n + 1) // 2 * 2
        ents = list(entries) + [0] * (pad - n)
        bs = 8 + 2 * len(ents)
        body += struct.pack("<II", page_off, bs)
        body += struct.pack(f"<{len(ents)}H", *ents)
        count += n
    payload = bytes(body)
    return struct.pack("<ii", len(payload), count) + payload


def build_image(*, imports: list[tuple[str, int, list[int]]] | None = None,
                uid3: int = 0x1000AAA1, dll: bool = True,
                code_size: int = 1024, data_size: int = 64,
                header_extra: int = 0,
                code_reloc: bool = True, data_reloc: bool = True,
                corrupt: dict | None = None) -> bytes:
    corrupt = corrupt or {}
    imports = imports if imports is not None else []
    code = bytes(range(256)) * (code_size // 256 + 1)
    code = code[:code_size]
    data = b"\xAA" * data_size
    imp = build_import_section(imports) if imports else b""
    # 代码重定位条目：type/offset 均 4 对齐且 <= code_size-4
    crel = build_reloc_section([(0, [0x1004, 0x2008, 0x300C])]) if code_reloc else b""
    drel = build_reloc_section([(0, [0x1004, 0x2008])]) if data_reloc else b""

    co = HEADER_SIZE + header_extra
    imp_off = co + code_size + data_size
    crel_off = imp_off + len(imp) if code_reloc else 0
    drel_off = (crel_off + len(crel)) if code_reloc else (imp_off + len(imp)) if data_reloc else 0

    uid1 = UID1_DLL if dll else UID1_EXE
    flags = FLAGS_DLL if dll else FLAGS_EXE

    h = bytearray(co)
    struct.pack_into("<3I", h, 0, uid1, UID2_SHARED, uid3)
    struct.pack_into("<I", h, 12, uid_checksum(uid1, UID2_SHARED, uid3))
    struct.pack_into("<I", h, 16, struct.unpack("<I", SIG)[0])
    struct.pack_into("<I", h, 20, 0)  # 占位，末尾回填 CRC
    struct.pack_into("<I", h, 24, 0x00010000)
    struct.pack_into("<I", h, 28, 0)  # 未压缩
    struct.pack_into("<I", h, 44, flags)
    struct.pack_into("<i", h, 48, code_size)
    struct.pack_into("<i", h, 52, data_size)
    struct.pack_into("<i", h, 56, 0x1000)
    struct.pack_into("<i", h, 60, 0x100000)
    struct.pack_into("<i", h, 64, 0x2000)
    struct.pack_into("<i", h, 68, 0)
    struct.pack_into("<I", h, 72, 0)
    struct.pack_into("<I", h, 76, 0x100000)
    struct.pack_into("<I", h, 80, 0x200000)
    struct.pack_into("<i", h, 84, len(imports))
    struct.pack_into("<I", h, 88, 0)
    struct.pack_into("<i", h, 92, 0)
    struct.pack_into("<i", h, 96, code_size)
    struct.pack_into("<I", h, 100, co)
    struct.pack_into("<I", h, 104, co + code_size)
    struct.pack_into("<I", h, 108, imp_off if imports else 0)
    struct.pack_into("<I", h, 112, crel_off)
    struct.pack_into("<I", h, 116, drel_off)
    struct.pack_into("<H", h, 120, 0x1000)
    struct.pack_into("<H", h, 122, 0x2001)  # ARMv5
    struct.pack_into("<I", h, 124, 0)
    struct.pack_into("<I", h, 128, 0)
    struct.pack_into("<I", h, 132, 0x70000001)
    struct.pack_into("<I", h, 136, 0)
    struct.pack_into("<I", h, 140, 0)
    struct.pack_into("<I", h, 144, 0)
    struct.pack_into("<I", h, 148, 0)
    struct.pack_into("<H", h, 152, 0)
    h[154] = 0
    h[155] = 0
    # 头部 CRC 回填（覆盖完整 co 字节）
    struct.pack_into("<I", h, 20, header_crc(bytes(h)))

    img = bytes(h) + code + data + imp + crel + drel

    # 损坏开关
    if corrupt.get("bad_uid1"):
        img = struct.pack("<I", 0xDEADBEEF) + img[4:]
    if corrupt.get("bad_signature"):
        img = img[:16] + b"\x00\x00\x00\x00" + img[20:]
    if corrupt.get("bad_header_crc"):
        img = img[:20] + struct.pack("<I", 0x12345678) + img[24:]
    if corrupt.get("bad_uid_crc"):
        img = img[:12] + struct.pack("<I", 0x00000000) + img[16:]
    if corrupt.get("compressed"):
        img = img[:28] + struct.pack("<I", 1) + img[32:]
    if corrupt.get("reloc_count_plus_1"):
        off = crel_off + 4
        cur = struct.unpack_from("<i", img, off)[0]
        img = img[:off] + struct.pack("<i", cur + 1) + img[off + 4:]
    if corrupt.get("reloc_count_minus_1"):
        off = crel_off + 4
        cur = struct.unpack_from("<i", img, off)[0]
        img = img[:off] + struct.pack("<i", cur - 1) + img[off + 4:]
    if corrupt.get("reloc_page_unaligned"):
        off = crel_off + 8
        img = img[:off] + struct.pack("<I", 1) + img[off + 4:]
    if corrupt.get("reloc_bad_type"):
        # 把首个条目类型改成 0xF（非法）
        off = crel_off + 16
        img = img[:off] + struct.pack("<H", 0xF004) + img[off + 2:]
    if corrupt.get("reloc_target_out_of_range"):
        # 把数据重定位首条目改成越界偏移（type1 + offset 0xFF0 > data_size-4）
        off = drel_off + 16
        img = img[:off] + struct.pack("<H", 0x1FF0) + img[off + 2:]
    if corrupt.get("import_slot_at_code_size"):
        # 把首个导入槽设为 code_size（越界）
        off = imp_off + 12
        img = img[:off] + struct.pack("<I", code_size) + img[off + 4:]
    if corrupt.get("import_slot_huge"):
        # 命名负例：slot = 2147483632（Codex IAT 越界负例同量级）
        off = imp_off + 12
        img = img[:off] + struct.pack("<I", 2147483632) + img[off + 4:]
    if corrupt.get("import_range_overlap_data"):
        # 把 iImportOffset 指回数据区，制造 IMPORT_RANGE/重叠
        img = img[:108] + struct.pack("<I", HEADER_SIZE + code_size) + img[112:]
    if corrupt.get("truncate_import"):
        img = img[:imp_off + 8]
    # 头部字段若被前面的损坏开关改动，需重算头部 CRC，使特定检查（而非 HEADER_CRC）
    # 先触发；仅 bad_header_crc 有意保留错误 CRC。
    if not corrupt.get("bad_header_crc"):
        hdr = bytearray(img[:co])
        struct.pack_into("<I", hdr, 20, header_crc(bytes(hdr)))
        img = bytes(hdr) + img[co:]
    return img
