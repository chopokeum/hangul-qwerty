from pathlib import Path

from hangul_qwerty.jamo_data import *

_DELIMITER = ", "
_REFERENCE_URL = "https://www.compart.com/en/unicode"


def fmt_unicode(value: int) -> str:
    """Format a Unicode code point as U+XXXX."""
    return f"U+{value:04X}"


def format_codepoint(value: int) -> str:
    code = fmt_unicode(value)
    return f"[{code}]({_REFERENCE_URL}/{code})"


def codepoint_to_str(codepoint: JamoCodePoint) -> str:
    jamos = (
        ("초성", codepoint.choseong),
        ("중성", codepoint.jungseong),
        ("종성", codepoint.jongseong),
    )

    return _DELIMITER.join(
        "{}: {} ({})".format(name, format_codepoint(value), chr(value))
        for name, value in jamos
        if value is not None
    )


def compat_codepoint_to_str(compat_codepoint: int) -> str:
    return "{} ({})".format(format_codepoint(compat_codepoint), chr(compat_codepoint))


def qwerty_to_str(qwerty: tuple[int, ...]) -> str:
    return _DELIMITER.join(
        "{} ({})".format(format_codepoint(q), chr(q)) for q in qwerty
    )


def test_generate_markdown_tbl():
    lines = [
        "# 코드 포인트 (Code point)\n",
        "| 한글 자모(Hangul Jamo) | 한글 호환 자모(Hangul Compatibility Jamo) | 로마자 기본(Basic Latin) |",
        "| -- | -- | -- |",
    ]

    for jamo in SIMPLE_JAMOS:
        lines.append(
            f"| {codepoint_to_str(jamo.codepoint)} "
            f"| {compat_codepoint_to_str(jamo.compat_codepoint)} "
            f"| {qwerty_to_str(jamo.qwerty)} |"
        )

    for title, jamos in (
        ("복합 모음 (중성)", DOUBLE_JUNGSEONG),
        ("복합 자음 (종성)", DOUBLE_JONGSEONG),
    ):
        lines.extend(
            [
                f"\n## {title}\n",
                "| 한글 자모(Hangul Jamo) | 한글 호환 자모(Hangul Compatibility Jamo) | 구성 요소 |",
                "| -- | -- | -- |",
            ]
        )

        for jamo in jamos:
            first, second = jamo.split
            lines.append(
                f"| {codepoint_to_str(jamo.codepoint)} "
                f"| {compat_codepoint_to_str(jamo.compat_codepoint)} "
                f"| ({chr(first.compat_codepoint)}) + ({chr(second.compat_codepoint)}) |"
            )

    current_dir = Path(__file__).resolve().parent
    project_dir = current_dir.parent
    output_path = project_dir / "docs" / "CODEPOINT.md"

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        file.write("\n".join(lines))
