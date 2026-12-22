"""校验结果模型与错误码。"""
from __future__ import annotations

import enum
from dataclasses import dataclass, field, asdict


class Status(str, enum.Enum):
    VALID = "VALID"
    INVALID = "INVALID"
    UNSUPPORTED = "UNSUPPORTED"


class ReasonCode(str, enum.Enum):
    # 身份 / Profile（UNSUPPORTED 或基础 INVALID）
    HEADER_TRUNCATED = "HEADER_TRUNCATED"
    NOT_E32_UID1 = "NOT_E32_UID1"
    NOT_E32_SIGNATURE = "NOT_E32_SIGNATURE"
    UNSUPPORTED_COMPRESSED = "UNSUPPORTED_COMPRESSED"
    UNSUPPORTED_NON_V_HEADER = "UNSUPPORTED_NON_V_HEADER"
    UNSUPPORTED_PE2 = "UNSUPPORTED_PE2"
    UNSUPPORTED_CPU = "UNSUPPORTED_CPU"
    UNSUPPORTED_SHORT_HEADER = "UNSUPPORTED_SHORT_HEADER"
    # 结构 / 完整性（P1）
    CODE_RANGE = "CODE_RANGE"
    DATA_RANGE = "DATA_RANGE"
    IMPORT_RANGE = "IMPORT_RANGE"
    IMPORT_BLOCK = "IMPORT_BLOCK"
    IMPORT_COUNT = "IMPORT_COUNT"
    IMPORT_NAME = "IMPORT_NAME"
    SECTION_OVERLAP = "SECTION_OVERLAP"
    # P2 重定位数量
    RELOC_COUNT_MISMATCH = "RELOC_COUNT_MISMATCH"
    # P3 重定位页/类型/目标
    RELOC_HEADER = "RELOC_HEADER"
    RELOC_RANGE = "RELOC_RANGE"
    RELOC_BLOCK = "RELOC_BLOCK"
    RELOC_BLOCK_SIZE = "RELOC_BLOCK_SIZE"
    RELOC_PAGE = "RELOC_PAGE"
    RELOC_TYPE = "RELOC_TYPE"
    RELOC_TARGET = "RELOC_TARGET"
    # P4 导入 IAT 槽
    IMPORT_SLOT = "IMPORT_SLOT"
    # P5 完整性
    HEADER_CRC = "HEADER_CRC"
    UID_CRC = "UID_CRC"


@dataclass
class FieldSummary:
    uid1: int | None = None
    uid2: int | None = None
    uid3: int | None = None
    cpu: int | None = None
    module_version: int | None = None
    header_size: int | None = None
    header_variant: str | None = None
    compression_type: int | None = None
    import_format: int | None = None
    code_size: int | None = None
    data_size: int | None = None
    bss_size: int | None = None
    code_offset: int | None = None
    data_offset: int | None = None
    import_offset: int | None = None
    code_reloc_offset: int | None = None
    data_reloc_offset: int | None = None
    dll_ref_table_count: int | None = None


@dataclass
class ValidationResult:
    status: Status
    reason_code: ReasonCode | None = None
    offset: int | None = None
    size: int | None = None
    field_name: str | None = None
    details: str = ""
    sha256: str = ""
    tool: str = "e32strict"
    tool_version: str = "1.0.0"
    profile: str = ""
    input_size: int = 0
    header: FieldSummary = field(default_factory=FieldSummary)
    import_blocks: int = 0
    import_slots: int = 0
    import_slot_bad: int = 0
    reloc_sections: list[dict] = field(default_factory=list)  # code/data 各自 live/declared/pages/unaligned
    roundtrip_full_header_ok: bool | None = None
    notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        d = asdict(self)
        d["status"] = self.status.value
        d["reason_code"] = self.reason_code.value if self.reason_code else None
        return d


class InternalError(Exception):
    """验证器内部错误，不得伪装成输入非法。"""
