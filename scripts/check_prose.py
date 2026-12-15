#!/usr/bin/env python3
"""Deterministic prose checks for Western fantasy drafts.

This script only checks things a machine can decide: length, ASCII quote
leakage, placeholders, overlong setting paragraphs, outline-shaped output, and
a few style hints. It does not judge literary quality.

Examples:
    python scripts/check_prose.py --file chapter-01.md --lang zh \
        --min-chars 1200 --max-chars 1500
    python scripts/check_prose.py --file chapter-01.md --lang en \
        --min-words 900 --max-words 1100 --strict
    python scripts/check_prose.py --text "..." --lang auto --json

Exit code: 0 when the verdict is pass, 1 when it is fail.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SCHEMA = "western-fantasy.prose-check.v1"
HAN_RE = re.compile(r"[一-鿿]")
WORD_RE = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*")
BULLET_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\S", re.MULTILINE)
PLACEHOLDER_RE = re.compile(
    r"\bTODO\b|\bTBD\b|\bXXX\b|\[insert[^\]]*\]|\[待补充\]|\[占位\]|lorem ipsum|"
    r"\[[^\]]*placeholder[^\]]*\]",
    re.IGNORECASE,
)
CHINESE_ELLIPSIS_RE = re.compile(r"\.{3,}")
FIRST_PERSON_ZH = re.compile(r"我(?!们)|我们")
THIRD_PERSON_ZH = re.compile(r"他(?!们)|她(?!们)|他们|她们")
FIRST_PERSON_EN = re.compile(r"\b(?:I|me|my|mine|we|us|our|ours)\b", re.IGNORECASE)
THIRD_PERSON_EN = re.compile(r"\b(?:he|him|his|she|her|hers|they|them|their|theirs)\b", re.IGNORECASE)


def _check(check_id: str, status: str, detail: str, **extra: Any) -> dict[str, Any]:
    payload = {"id": check_id, "status": status, "detail": detail}
    payload.update(extra)
    return payload


def _han_count(text: str) -> int:
    return len(HAN_RE.findall(text or ""))


def _word_count(text: str) -> int:
    return len(WORD_RE.findall(text or ""))


def _paragraphs(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"\n\s*\n", text or "") if part.strip()]


def _detect_lang(text: str) -> str:
    han = _han_count(text)
    letters = len(re.findall(r"[A-Za-z]", text or ""))
    return "zh" if han >= max(20, letters * 0.5) else "en"


def _last_paragraph(text: str) -> str:
    paragraphs = _paragraphs(text)
    return paragraphs[-1] if paragraphs else ""


def run_checks(
    text: str,
    *,
    lang: str = "auto",
    min_chars: int | None = None,
    max_chars: int | None = None,
    min_words: int | None = None,
    max_words: int | None = None,
    strict: bool = False,
    file_path: str | None = None,
) -> dict[str, Any]:
    content = text or ""
    resolved_lang = _detect_lang(content) if lang in {"auto", ""} else lang
    checks: list[dict[str, Any]] = []

    checks.append(_check("non_empty", "pass" if content.strip() else "fail",
                         "file is non-empty" if content.strip() else "file is empty"))

    if resolved_lang == "zh":
        han = _han_count(content)
        chars = len(content)
        stats = {"language": "zh", "han": han, "chars": chars, "paragraphs": len(_paragraphs(content))}
        if min_chars is not None or max_chars is not None:
            low = min_chars if min_chars is not None else 0
            high = max_chars if max_chars is not None else 10**9
            status = "pass" if low <= han <= high else "fail"
            checks.append(_check("length", status, f"Han characters: {han}; expected {low}..{high}", actual=han))
        else:
            checks.append(_check("length", "pass", f"Han characters: {han} (no range given)", actual=han))
        straight_double = content.count('"')
        checks.append(_check(
            "ascii_double_quote", "fail" if straight_double else "pass",
            f"ASCII double quotes: {straight_double}; use “ ” or 「 」 in Chinese prose",
            actual=straight_double,
        ))
        straight_single = content.count("'")
        checks.append(_check(
            "ascii_single_quote", "warn" if straight_single else "pass",
            f"ASCII single quotes: {straight_single}; acceptable in names, avoid elsewhere",
            actual=straight_single,
        ))
        ellipsis = len(CHINESE_ELLIPSIS_RE.findall(content))
        checks.append(_check(
            "chinese_ellipsis", "warn" if ellipsis else "pass",
            f"ASCII ellipsis sequences: {ellipsis}; Chinese prose should use ……",
            actual=ellipsis,
        ))
    else:
        words = _word_count(content)
        stats = {"language": "en", "words": words, "chars": len(content), "paragraphs": len(_paragraphs(content))}
        if min_words is not None or max_words is not None:
            low = min_words if min_words is not None else 0
            high = max_words if max_words is not None else 10**9
            status = "pass" if low <= words <= high else "fail"
            checks.append(_check("length", status, f"words: {words}; expected {low}..{high}", actual=words))
        else:
            checks.append(_check("length", "pass", f"words: {words} (no range given)", actual=words))
        first = len(FIRST_PERSON_EN.findall(content))
        third = len(THIRD_PERSON_EN.findall(content))
        checks.append(_check(
            "pov_hint", "warn" if first and third and min(first, third) / max(first, third) > 0.35 else "pass",
            f"first-person markers={first}, third-person markers={third}; mixed POV may be intentional",
            actual={"first": first, "third": third},
        ))

    placeholders = PLACEHOLDER_RE.findall(content)
    checks.append(_check(
        "placeholder", "fail" if placeholders else "pass",
        f"placeholders found: {placeholders[:5]}" if placeholders else "no placeholders",
        actual=placeholders[:20],
    ))

    paragraphs = _paragraphs(content)
    limit = 200 if resolved_lang == "zh" else 150
    overlong: list[dict[str, Any]] = []
    for index, paragraph in enumerate(paragraphs, start=1):
        size = _han_count(paragraph) if resolved_lang == "zh" else _word_count(paragraph)
        if size > limit:
            overlong.append({"paragraph": index, "size": size, "limit": limit})
    checks.append(_check(
        "paragraph_length", "warn" if overlong else "pass",
        f"{len(overlong)} paragraph(s) exceed {limit} {'Han chars' if resolved_lang == 'zh' else 'words'}; split into action/dialogue/consequence",
        actual=overlong[:10],
    ))

    non_empty_lines = [line for line in content.splitlines() if line.strip()]
    bullet_lines = len(BULLET_RE.findall(content))
    outline_ratio = bullet_lines / len(non_empty_lines) if non_empty_lines else 0.0
    outline_like = outline_ratio >= 0.35 and (
        (_han_count(content) < 600) if resolved_lang == "zh" else (_word_count(content) < 400)
    )
    checks.append(_check(
        "prose_not_outline", "warn" if outline_like else "pass",
        f"bullet lines={bullet_lines}/{len(non_empty_lines)} ({outline_ratio:.0%}); brief prose is expected",
        actual={"bullet_ratio": round(outline_ratio, 3)},
    ))

    last = _last_paragraph(content)
    hook_hint = bool(re.search(r"[?？!！…]$", last.strip())) or any(
        word in last for word in ("决定", "选择", "转身", "门开", "回答", "问", "decided", "chose", "door", "asked")
    )
    checks.append(_check(
        "hook_hint", "pass" if hook_hint else "warn",
        "last paragraph hints at a turn/question/threat/decision" if hook_hint else "hook not obvious; verify manually",
        actual=last[-80:],
    ))

    if resolved_lang == "zh":
        first = len(FIRST_PERSON_ZH.findall(content))
        third = len(THIRD_PERSON_ZH.findall(content))
        checks.append(_check(
            "pov_hint", "warn" if first and third and min(first, third) / max(first, third) > 0.35 else "pass",
            f"first-person markers={first}, third-person markers={third}; mixed POV may be intentional",
            actual={"first": first, "third": third},
        ))

    failed = any(check["status"] == "fail" for check in checks)
    warned = any(check["status"] == "warn" for check in checks)
    verdict = "fail" if failed or (strict and warned) else "pass"
    return {
        "schema": SCHEMA,
        "file": file_path,
        "lang": resolved_lang,
        "verdict": verdict,
        "strict": bool(strict),
        "stats": stats,
        "checks": checks,
        "failed": [check["id"] for check in checks if check["status"] == "fail"],
        "warnings": [check["id"] for check in checks if check["status"] == "warn"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic prose checks for Western fantasy drafts")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--file", help="file to check")
    source.add_argument("--text", help="inline text to check")
    parser.add_argument("--lang", choices=["auto", "zh", "en"], default="auto")
    parser.add_argument("--min-chars", type=int, dest="min_chars")
    parser.add_argument("--max-chars", type=int, dest="max_chars")
    parser.add_argument("--min-words", type=int, dest="min_words")
    parser.add_argument("--max-words", type=int, dest="max_words")
    parser.add_argument("--strict", action="store_true", help="treat warnings as failures")
    parser.add_argument("--json", action="store_true", help="kept for symmetry; output is always JSON")
    args = parser.parse_args(argv)

    if args.file:
        path = Path(args.file)
        if not path.is_file():
            result = {
                "schema": SCHEMA,
                "file": str(path),
                "lang": args.lang,
                "verdict": "fail",
                "checks": [_check("file_exists", "fail", f"file not found: {path}")],
                "stats": {},
                "failed": ["file_exists"],
                "warnings": [],
            }
        else:
            text = path.read_text(encoding="utf-8-sig", errors="replace")
            result = run_checks(
                text,
                lang=args.lang,
                min_chars=args.min_chars,
                max_chars=args.max_chars,
                min_words=args.min_words,
                max_words=args.max_words,
                strict=args.strict,
                file_path=str(path),
            )
    else:
        result = run_checks(
            args.text or "",
            lang=args.lang,
            min_chars=args.min_chars,
            max_chars=args.max_chars,
            min_words=args.min_words,
            max_words=args.max_words,
            strict=args.strict,
            file_path=None,
        )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("verdict") == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
