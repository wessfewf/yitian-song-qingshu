#!/usr/bin/env python3
"""Deterministic consistency checks for the Yitian novel repository.

This script deliberately does not decide plot semantics. It validates hard repository
invariants and emits non-fatal semantic watch warnings that Codex must review in context.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "正文主体manifest.txt"
RULES = ROOT / "checks" / "project_rules.json"

CHAPTER_FILE_RE = re.compile(r"第(?P<num>\d{3})章_(?P<title>.+)\.md$")
# 历史正文标题既有“第001章”也有“第9章”等格式；读取时兼容1—3位数字，
# 但仍要求章节号与文件名指向同一章。
CHAPTER_H1_RE = re.compile(r"^#\s*第(?P<num>\d{1,3})章\s+(?P<title>.+?)\s*$")
CURRENT_COMPLETED_RE = re.compile(r"当前实际创作：第(?P<num>\d+)章")


@dataclass(frozen=True)
class ManifestEntry:
    path: str
    bytes_expected: int
    chars_expected: int | None
    sha256_expected: str
    chapter: int
    title: str


class Reporter:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.notes: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)

    def emit(self) -> None:
        for msg in self.errors:
            print(f"ERROR: {msg}")
        for msg in self.warnings:
            print(f"WARNING: {msg}")
        for msg in self.notes:
            print(f"NOTE: {msg}")
        print(
            f"SUMMARY: {len(self.errors)} error(s), "
            f"{len(self.warnings)} warning(s), {len(self.notes)} note(s)"
        )


def load_json(path: Path, reporter: Reporter) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        reporter.error(f"missing config: {path.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        reporter.error(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")
    return {}


def non_whitespace_chars(text: str) -> int:
    return sum(1 for ch in text if not ch.isspace())


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_manifest(reporter: Reporter) -> list[ManifestEntry]:
    if not MANIFEST.exists():
        reporter.error("missing 正文主体manifest.txt")
        return []

    entries: list[ManifestEntry] = []
    seen_paths: set[str] = set()
    seen_chapters: set[int] = set()
    for lineno, raw in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("|")
        if len(parts) != 4:
            reporter.error(f"manifest line {lineno}: expected 4 fields, got {len(parts)}")
            continue
        rel, bytes_s, chars_s, sha = parts
        m = CHAPTER_FILE_RE.search(rel)
        if not m:
            reporter.error(f"manifest line {lineno}: invalid chapter filename: {rel}")
            continue
        try:
            bytes_expected = int(bytes_s)
            chars_expected = None if chars_s == "-" else int(chars_s)
        except ValueError:
            reporter.error(f"manifest line {lineno}: invalid numeric field")
            continue
        chapter = int(m.group("num"))
        title = m.group("title")
        if rel in seen_paths:
            reporter.error(f"duplicate manifest path: {rel}")
        if chapter in seen_chapters:
            reporter.error(f"duplicate chapter number in manifest: {chapter:03d}")
        seen_paths.add(rel)
        seen_chapters.add(chapter)
        entries.append(
            ManifestEntry(rel, bytes_expected, chars_expected, sha, chapter, title)
        )
    return entries


def check_required_files(config: dict, reporter: Reporter) -> None:
    for rel in config.get("required_files", []):
        if not (ROOT / rel).exists():
            reporter.error(f"required file missing: {rel}")


def check_manifest_entries(entries: list[ManifestEntry], reporter: Reporter) -> None:
    if not entries:
        return

    chapters = sorted(e.chapter for e in entries)
    expected = list(range(chapters[0], chapters[-1] + 1))
    if chapters != expected:
        missing = sorted(set(expected) - set(chapters))
        reporter.warn(
            f"manifest chapter sequence has gaps: {missing}; "
            "non-contiguous formal archive is allowed, but Codex must verify the gap is intentional"
        )

    manifest_paths = {e.path for e in entries}
    body_paths: set[str] = set()
    for candidate in ROOT.rglob("第???章_*.md"):
        if "正文" in candidate.parts:
            body_paths.add(candidate.relative_to(ROOT).as_posix())
    unregistered = sorted(body_paths - manifest_paths)
    if unregistered:
        reporter.error(
            "formal body file(s) exist outside manifest: " + ", ".join(unregistered)
        )

    for e in entries:
        path = ROOT / e.path
        if not path.exists():
            reporter.error(f"manifest body file missing: {e.path}")
            continue
        data = path.read_bytes()
        if len(data) != e.bytes_expected:
            reporter.error(
                f"byte count mismatch {e.path}: manifest={e.bytes_expected}, actual={len(data)}"
            )
        digest = sha256_bytes(data)
        if digest != e.sha256_expected:
            reporter.error(
                f"sha256 mismatch {e.path}: manifest={e.sha256_expected}, actual={digest}"
            )
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            reporter.error(f"body file is not valid UTF-8: {e.path}")
            continue
        if e.chars_expected is not None:
            actual_chars = non_whitespace_chars(text)
            if actual_chars != e.chars_expected:
                reporter.error(
                    f"non-whitespace char count mismatch {e.path}: "
                    f"manifest={e.chars_expected}, actual={actual_chars}"
                )
        first_nonempty = next((ln for ln in text.splitlines() if ln.strip()), "")
        hm = CHAPTER_H1_RE.match(first_nonempty)
        if not hm:
            reporter.warn(
                f"chapter H1 uses an unrecognized historical format: {e.path}; "
                "filename/manifest remain authoritative, manual review only"
            )
        else:
            hnum = int(hm.group("num"))
            htitle = hm.group("title").strip()
            if hnum != e.chapter:
                reporter.error(
                    f"chapter number mismatch {e.path}: filename={e.chapter:03d}, H1={hnum:03d}"
                )
            if htitle != e.title:
                reporter.error(
                    f"chapter title mismatch {e.path}: filename={e.title!r}, H1={htitle!r}"
                )


def iter_body_text(entries: Iterable[ManifestEntry]) -> Iterable[tuple[ManifestEntry, str]]:
    for entry in entries:
        path = ROOT / entry.path
        if path.exists():
            try:
                yield entry, path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue


def check_hard_body_markers(entries: list[ManifestEntry], config: dict, reporter: Reporter) -> None:
    markers = config.get("hard_body_markers", [])
    for entry, text in iter_body_text(entries):
        for marker in markers:
            pattern = marker.get("pattern", "")
            if not pattern:
                continue
            if re.search(pattern, text, re.MULTILINE):
                reporter.error(
                    f"body contains forbidden editing residue [{marker.get('id','unnamed')}]: {entry.path}"
                )


def check_semantic_watch(entries: list[ManifestEntry], config: dict, reporter: Reporter) -> None:
    rules = config.get("semantic_watch", [])
    for entry, text in iter_body_text(entries):
        for rule in rules:
            min_ch = int(rule.get("min_chapter", 1))
            max_ch = int(rule.get("max_chapter", 999999))
            if not (min_ch <= entry.chapter <= max_ch):
                continue
            pattern = rule.get("pattern", "")
            if not pattern:
                continue
            if re.search(pattern, text, re.MULTILINE):
                reporter.warn(
                    f"semantic watch [{rule.get('id','unnamed')}] in chapter {entry.chapter:03d}: "
                    f"{rule.get('message','manual review required')}"
                )


def check_current_state(entries: list[ManifestEntry], reporter: Reporter) -> None:
    current = ROOT / "当前创作状态.md"
    if not current.exists() or not entries:
        return
    text = current.read_text(encoding="utf-8")
    m = CURRENT_COMPLETED_RE.search(text)
    if not m:
        reporter.warn("当前创作状态.md does not expose a parseable '当前实际创作：第N章' line")
        return
    creative = int(m.group("num"))
    archived = max(e.chapter for e in entries)
    if creative < archived:
        reporter.error(
            f"current creative chapter {creative} is behind archived manifest chapter {archived}"
        )
    elif creative > archived:
        reporter.note(
            f"creative progress ({creative}) is ahead of formal manifest archive ({archived}); "
            "this is allowed and must not be auto-backfilled"
        )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--strict-warnings",
        action="store_true",
        help="return failure if semantic watch warnings exist; not recommended for normal CI",
    )
    args = parser.parse_args()

    reporter = Reporter()
    config = load_json(RULES, reporter)
    check_required_files(config, reporter)
    entries = parse_manifest(reporter)
    check_manifest_entries(entries, reporter)
    check_hard_body_markers(entries, config, reporter)
    check_semantic_watch(entries, config, reporter)
    check_current_state(entries, reporter)
    reporter.emit()

    if reporter.errors:
        return 1
    if args.strict_warnings and reporter.warnings:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
