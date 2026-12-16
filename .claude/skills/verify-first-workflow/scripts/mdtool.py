"""Tạo và cập nhật header file Markdown theo quy ước của skill.

Lệnh:
  python mdtool.py now
  python mdtool.py new   <path.md> --title "Tên" --by "Người" [--purpose "..."] [--refs "..."]
  python mdtool.py touch <path.md> --by "Người" --note "đổi gì"
  python mdtool.py bump  <path_vN.md> --by "Người" --note "đổi gì"

Giờ mặc định UTC+7 (đổi bằng --tz-hours). Chỉ dùng thư viện chuẩn.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

VERSION_RE = re.compile(r"_v(\d+)$")
LAST_UPDATED_RE = re.compile(r"^- \*\*Last Updated\*\*:.*$", re.MULTILINE)


def now_iso(tz_hours: int = 7) -> str:
    return datetime.now(timezone(timedelta(hours=tz_hours))).isoformat(timespec="seconds")


def version_of(path: Path) -> int | None:
    m = VERSION_RE.search(path.stem)
    return int(m.group(1)) if m else None


def build_header(title: str, by: str, ts: str, version: int | None,
                 purpose: str, refs: str, based_on: str = "", changes: str = "") -> str:
    vtag = f" (v{version})" if version is not None else ""
    lines = [
        f"# {title}{vtag}",
        "",
        f"- **Created**: {ts} ({by})",
        f"- **Last Updated**: {ts} ({by}) — tạo file",
        "- **Status**: To Do",
        "- **Duyệt**: chưa",
        f"- **Purpose**: {purpose or '<1 câu: file này để làm gì, ai đọc>'}",
    ]
    if based_on:
        lines.append(f"- **Dựa trên**: `{based_on}`")
    if changes:
        lines.append(f"- **Thay đổi so với v{version - 1}**: {changes}")
    lines += [f"- **References**: {refs or '<đường dẫn tương đối>'}", "", "---", ""]
    return "\n".join(lines)


def cmd_new(a: argparse.Namespace) -> None:
    path = Path(a.path)
    if path.exists():
        sys.exit(f"Đã tồn tại: {path}. Dùng 'touch' hoặc 'bump'.")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_header(a.title, a.by, now_iso(a.tz_hours), version_of(path),
                                 a.purpose, a.refs), encoding="utf-8")
    print(path)


def set_last_updated(text: str, line: str) -> str:
    if not LAST_UPDATED_RE.search(text):
        sys.exit("Không thấy dòng '- **Last Updated**:' trong header.")
    return LAST_UPDATED_RE.sub(lambda _: line, text, count=1)


def cmd_touch(a: argparse.Namespace) -> None:
    path = Path(a.path)
    text = path.read_text(encoding="utf-8")
    line = f"- **Last Updated**: {now_iso(a.tz_hours)} ({a.by}) — {a.note}"
    path.write_text(set_last_updated(text, line), encoding="utf-8")
    print(line)


def cmd_bump(a: argparse.Namespace) -> None:
    src = Path(a.path)
    v = version_of(src)
    if v is None:
        sys.exit("Tên file không có hậu tố _vN.")
    dst = src.with_name(VERSION_RE.sub(f"_v{v + 1}", src.stem) + src.suffix)
    if dst.exists():
        sys.exit(f"Đã tồn tại: {dst}. Luôn sửa bản số lớn nhất.")
    text = src.read_text(encoding="utf-8")
    ts = now_iso(a.tz_hours)
    text = re.sub(r"^(# .*?)\(v\d+\)[ \t]*$", rf"\1(v{v + 1})", text, count=1, flags=re.MULTILINE)
    text = re.sub(r"^- \*\*Created\*\*:.*$", f"- **Created**: {ts} ({a.by})", text,
                  count=1, flags=re.MULTILINE)
    text = set_last_updated(text, f"- **Last Updated**: {ts} ({a.by}) — tạo từ v{v}")
    text = re.sub(r"^- \*\*Duyệt\*\*:.*$", "- **Duyệt**: chưa", text, count=1, flags=re.MULTILINE)
    # Thay hoặc chèn 2 dòng "Dựa trên" / "Thay đổi so với" ngay sau dòng Purpose.
    text = re.sub(r"^- \*\*(Dựa trên|Thay đổi so với v\d+)\*\*:.*\n", "", text, flags=re.MULTILINE)
    extra = f"- **Dựa trên**: `{src.name}`\n- **Thay đổi so với v{v}**: {a.note}\n"
    text, n = re.subn(r"^(- \*\*Purpose\*\*:.*\n)", lambda m: m.group(1) + extra, text,
                      count=1, flags=re.MULTILINE)
    if n == 0:
        sys.exit("Không thấy dòng '- **Purpose**:' trong header; thêm tay rồi chạy lại.")
    dst.write_text(text, encoding="utf-8")
    print(dst)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tz-hours", type=int, default=7)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("now")
    n = sub.add_parser("new")
    n.add_argument("path"); n.add_argument("--title", required=True); n.add_argument("--by", required=True)
    n.add_argument("--purpose", default=""); n.add_argument("--refs", default="")
    for name in ("touch", "bump"):
        s = sub.add_parser(name)
        s.add_argument("path"); s.add_argument("--by", required=True); s.add_argument("--note", required=True)
    a = p.parse_args()
    if a.cmd == "now":
        print(now_iso(a.tz_hours))
    else:
        {"new": cmd_new, "touch": cmd_touch, "bump": cmd_bump}[a.cmd](a)


if __name__ == "__main__":
    main()
