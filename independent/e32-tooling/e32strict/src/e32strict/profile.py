"""ValidationProfile：验证器支持范围的显式声明。

只有当前 Profile 明确覆盖的格式约束才判 VALID；未覆盖的合法格式一律
UNSUPPORTED，禁止把 UNSUPPORTED 当作 VALID。
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ValidationProfile:
    name: str
    description: str
    header_version_bits: frozenset[int]     # 支持的头部版本位（2=V）
    min_header_size: int                     # 支持的最小头部长度（156）
    allowed_cpu: frozenset[int]              # 支持的 iCpuIdentifier
    allowed_import_formats: frozenset[int]   # 支持的导入格式（1=ELF）
    allowed_reloc_types: frozenset[int]      # 支持的重定位类型高位（1/2/3）
    page_alignment: int                      # 页偏移对齐（4096）
    compression_supported: bool = False
    extended_header_supported: bool = True   # 是否支持 >156 扩展头（保留字节+CRC 校验）
    note: str = ""


# 唯一已用真实样本证明的 Profile：E32 V 头、ARMv5、ELF 导入、未压缩。
PROFILE_E32V_ARMv5_ELF = ValidationProfile(
    name="E32V_ARMv5_ELF",
    description=(
        "E32 V 头（header_size>=156）、未压缩、导入格式 ELF、CPU ARMv5(0x2001)、"
        "重定位类型 {1,2,3}、页对齐 4096。依据：WB-SR-080 141 唯一映像实测 + "
        "CD-SRC-REVIEW-001 独立边界复测（104 干净通过 / 1 IAT 越界负例）。"
    ),
    header_version_bits=frozenset({2}),
    min_header_size=156,
    allowed_cpu=frozenset({0x2001}),
    allowed_import_formats=frozenset({1}),
    allowed_reloc_types=frozenset({1, 2, 3}),
    page_alignment=4096,
    compression_supported=False,
    extended_header_supported=True,
    note=(
        "扩展头 >156 字节：0..155 字段按已知布局解释，156..header_size 字节作为"
        "不透明尾段保留并纳入完整头 CRC 与全长往返；不解释尾段内部结构。"
    ),
)

SUPPORTED_PROFILES = {PROFILE_E32V_ARMv5_ELF.name: PROFILE_E32V_ARMv5_ELF}
