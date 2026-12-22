"""命令行入口。

用法：
    python -B -m e32strict validate <文件> [--json] [--profile NAME]
    python -B -m e32strict batch --files a.dll b.dll [--json] [--root DIR]
    python -B -m e32strict batch --manifest list.json [--json]
    python -B -m e32strict batch --scan-dir DIR [--ext .dll] [--max-files N] [--root DIR]

退出码：0 = 全部 VALID；1 = 存在 INVALID/UNSUPPORTED；2 = 用法/输入错误。
"""
from __future__ import annotations

import argparse
import json
import os
import sys

from .profile import SUPPORTED_PROFILES, ValidationProfile
from .validate import validate_e32
from .result import Status


def _read(path: str) -> bytes:
    with open(path, "rb") as f:
        return f.read()


def _profile(name: str) -> ValidationProfile:
    if name not in SUPPORTED_PROFILES:
        print(f"[错误] 未知 Profile: {name}（可用：{sorted(SUPPORTED_PROFILES)}）", file=sys.stderr)
        raise SystemExit(2)
    return SUPPORTED_PROFILES[name]


def _emit(res, as_json: bool) -> None:
    if as_json:
        print(json.dumps(res.to_dict(), ensure_ascii=False, sort_keys=True))
    else:
        print(f"{res.status.value}\t{res.reason_code.value if res.reason_code else '-'}"
              f"\t{res.field_name or '-'}\t{res.sha256[:12]}\t{res.details}")


def _load_paths(args) -> list[str]:
    paths: list[str] = []
    if getattr(args, "files", None):
        paths = list(args.files)
    elif getattr(args, "manifest", None):
        with open(args.manifest, encoding="utf-8-sig") as f:
            obj = json.load(f)
        entries = obj.get("files") if isinstance(obj, dict) else obj
        paths = [e if isinstance(e, str) else (e.get("path") or e.get("source")) for e in entries]
        paths = [p for p in paths if p]
    elif getattr(args, "scan_dir", None):
        ext = args.ext or ".dll"
        max_files = args.max_files or 1000
        hits = []
        for dirpath, dirnames, filenames in os.walk(args.scan_dir, followlinks=False):
            dirnames[:] = [d for d in dirnames if not os.path.islink(os.path.join(dirpath, d))]
            for fn in sorted(filenames):
                if fn.lower().endswith(ext.lower()):
                    hits.append(os.path.join(dirpath, fn))
                    if len(hits) >= max_files:
                        break
            if len(hits) >= max_files:
                break
        paths = hits
    return paths


def _guard(path: str, root: str | None) -> str:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"不存在: {path}")
    if os.path.islink(path):
        raise ValueError(f"拒绝符号链接: {path}")
    real = os.path.realpath(path)
    if root:
        rroot = os.path.realpath(root)
        if not (real == rroot or real.startswith(rroot + os.sep)):
            raise ValueError(f"越权: {path} -> {real}")
    return real


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="e32strict", description="E32 严格格式验证器")
    p.add_argument("--json", action="store_true", help="机器 JSON 报告")
    p.add_argument("--profile", default="E32V_ARMv5_ELF", help="ValidationProfile 名")
    p.add_argument("--root", help="授权根：拒绝越权输入")
    sub = p.add_subparsers(dest="cmd", required=True)

    pv = sub.add_parser("validate", help="校验单文件")
    pv.add_argument("file")

    pb = sub.add_parser("batch", help="批量：显式清单/有限目录")
    g = pb.add_mutually_exclusive_group(required=True)
    g.add_argument("--files", nargs="+")
    g.add_argument("--manifest")
    g.add_argument("--scan-dir")
    pb.add_argument("--ext", default=".dll")
    pb.add_argument("--max-files", type=int, default=1000)

    args = p.parse_args(argv)
    profile = _profile(args.profile)

    try:
        if args.cmd == "validate":
            paths = [args.file]
        else:
            paths = _load_paths(args)
    except (OSError, ValueError, FileNotFoundError) as ex:
        print(f"[错误] {ex}", file=sys.stderr)
        return 2

    bad = 0
    for path in paths:
        try:
            real = _guard(path, args.root)
        except (OSError, ValueError, FileNotFoundError) as ex:
            print(f"[拒绝] {ex}", file=sys.stderr)
            bad += 1
            continue
        data = _read(real)
        res = validate_e32(data, profile)
        _emit(res, args.json)
        if res.status != Status.VALID:
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
