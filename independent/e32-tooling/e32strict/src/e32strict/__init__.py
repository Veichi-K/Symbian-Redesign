"""e32strict：E32 严格格式验证器（WB-SRC-008）。

只读、离线、Host 独立；不执行/装载输入，不扫描全盘/ROM/TAR。
"""
from __future__ import annotations

from .profile import PROFILE_E32V_ARMv5_ELF, SUPPORTED_PROFILES, ValidationProfile
from .result import FieldSummary, ReasonCode, Status, ValidationResult
from .validate import TOOL_VERSION, validate_e32

__all__ = [
    "validate_e32", "ValidationResult", "ValidationProfile", "FieldSummary",
    "Status", "ReasonCode", "PROFILE_E32V_ARMv5_ELF", "SUPPORTED_PROFILES", "TOOL_VERSION",
]
