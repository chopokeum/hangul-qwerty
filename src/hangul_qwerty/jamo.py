from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class JamoCodePoint:
    choseong: int | None = None
    jungseong: int | None = None
    jongseong: int | None = None


class Jamo(Protocol):
    @property
    def codepoint(self) -> JamoCodePoint:
        """한글 자모(Hangul Jamo) 코드 포인트"""

    @property
    def compat_codepoint(self) -> int:
        """한글 호환 자모(Hangul Compatibility Jamo) 코드 포인트"""


@dataclass(frozen=True)
class SimpleJamo:
    codepoint: JamoCodePoint
    compat_codepoint: int
    qwerty: tuple[int, ...]


@dataclass(frozen=True)
class CompoundJamo:
    codepoint: JamoCodePoint
    compat_codepoint: int
    split: tuple[SimpleJamo, SimpleJamo]
