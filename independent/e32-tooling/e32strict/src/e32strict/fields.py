"""E32 头字段固定宽度映射（0..155 已知字段；156..header_size 为不透明尾段）。

字段图来源：WB-SRC-004 `e32fmt` 真实编译 ARM32 E32ImageHeaderV 布局（sizeof=156，
f32image.h:210），经 WB-SR-080 真实样本自洽（iCodeOffset==头部长度）复核。
宽度全部显式小端，不使用 native 对齐。
"""
from __future__ import annotations

import struct

# (name, offset, size, fmt)  fmt 取 struct 单值字符
FIELD_MAP: list[tuple[str, int, int, str]] = [
    ("iUid1", 0, 4, "<I"), ("iUid2", 4, 4, "<I"), ("iUid3", 8, 4, "<I"),
    ("iUidChecksum", 12, 4, "<I"), ("iSignature", 16, 4, "<I"),
    ("iHeaderCrc", 20, 4, "<I"), ("iModuleVersion", 24, 4, "<I"),
    ("iCompressionType", 28, 4, "<I"),
    ("iToolsMajor", 32, 1, "<B"), ("iToolsMinor", 33, 1, "<B"), ("iToolsBuild", 34, 2, "<H"),
    ("iTimeLo", 36, 4, "<I"), ("iTimeHi", 40, 4, "<I"),
    ("iFlags", 44, 4, "<I"),
    ("iCodeSize", 48, 4, "<i"), ("iDataSize", 52, 4, "<i"),
    ("iHeapSizeMin", 56, 4, "<i"), ("iHeapSizeMax", 60, 4, "<i"),
    ("iStackSize", 64, 4, "<i"), ("iBssSize", 68, 4, "<i"),
    ("iEntryPoint", 72, 4, "<I"), ("iCodeBase", 76, 4, "<I"), ("iDataBase", 80, 4, "<I"),
    ("iDllRefTableCount", 84, 4, "<i"), ("iExportDirOffset", 88, 4, "<I"),
    ("iExportDirCount", 92, 4, "<i"), ("iTextSize", 96, 4, "<i"),
    ("iCodeOffset", 100, 4, "<I"), ("iDataOffset", 104, 4, "<I"),
    ("iImportOffset", 108, 4, "<I"), ("iCodeRelocOffset", 112, 4, "<I"),
    ("iDataRelocOffset", 116, 4, "<I"),
    ("iProcessPriority", 120, 2, "<H"), ("iCpuIdentifier", 122, 2, "<H"),
    ("iUncompressedSize", 124, 4, "<I"), ("iSecureId", 128, 4, "<I"),
    ("iVendorId", 132, 4, "<I"), ("iCaps0", 136, 4, "<I"), ("iCaps1", 140, 4, "<I"),
    ("iExceptionDescriptor", 144, 4, "<I"), ("iSpare2", 148, 4, "<I"),
    ("iExportDescSize", 152, 2, "<H"), ("iExportDescType", 154, 1, "<B"),
    ("iExportDesc", 155, 1, "<B"),
]

KNOWN_HEADER_BYTES = 156


def parse_header_fields(data: bytes, header_size: int) -> dict[str, int]:
    if header_size < KNOWN_HEADER_BYTES:
        raise ValueError("header_size < 156")
    out: dict[str, int] = {}
    for name, off, size, fmt in FIELD_MAP:
        out[name] = struct.unpack_from(fmt, data, off)[0]
    return out


def serialize_header_fields(vals: dict[str, int], header_size: int, tail: bytes) -> bytes:
    """按固定宽度写回已知字段，并原样拼接 156..header_size 尾段。"""
    buf = bytearray(header_size)
    for name, off, size, fmt in FIELD_MAP:
        struct.pack_into(fmt, buf, off, vals[name])
    buf[KNOWN_HEADER_BYTES:] = tail
    return bytes(buf)


def full_header_roundtrip(data: bytes, header_size: int) -> bool:
    """解析→序列化→逐字节比较，覆盖完整 header_size 字节（含扩展头尾段）。"""
    if header_size < KNOWN_HEADER_BYTES or header_size > len(data):
        return False
    vals = parse_header_fields(data, header_size)
    tail = data[KNOWN_HEADER_BYTES:header_size]
    return serialize_header_fields(vals, header_size, tail) == data[:header_size]
