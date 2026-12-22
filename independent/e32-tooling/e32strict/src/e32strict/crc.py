"""E32 头部 CRC 与 UID checksum 的独立实现（对齐原生算法 + Codex 独立 oracle）。

- 头部 CRC：对 [0, iCodeOffset) 头字节计算 CRC-32（初值 0xffffffff，终值异或
  0xffffffff），计算前把 iHeaderCrc 字段置为 KIMAGE_CRC_INITIALISER=0xC90FDAA2。
  依据：WB-SR-080 105/105 头部 CRC 通过、Codex 复核 E32边界.py 同式。
- UID checksum：对 UID1+UID2+UID3 共 12 字节，分别对偶数字节与奇数字节做 CRC-16
  CCITT(0x1021)，结果组合为 (odd << 16) | even。依据：WB-SR-080 e32_builder 与
  Codex oracle 的 crc_hqx 同式，141 样本 30/30 抽样通过。
"""
from __future__ import annotations

import binascii
import struct

KIMAGE_CRC_INITIALISER = 0xC90FDAA2


def header_crc(data: bytes, header_size: int) -> int:
    """返回 [0, header_size) 头字节的 CRC-32（iHeaderCrc 置初始值后计算）。"""
    hdr = bytearray(data[:header_size])
    struct.pack_into("<I", hdr, 20, KIMAGE_CRC_INITIALISER)
    return (binascii.crc32(bytes(hdr), 0xFFFFFFFF) ^ 0xFFFFFFFF) & 0xFFFFFFFF


def uid_checksum(uid1: int, uid2: int, uid3: int) -> int:
    block = struct.pack("<3I", uid1, uid2, uid3)
    even = binascii.crc_hqx(block[0::2], 0)
    odd = binascii.crc_hqx(block[1::2], 0)
    return ((odd << 16) | even) & 0xFFFFFFFF
