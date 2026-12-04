from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class JamoCodePoint:
    choseong: int | None = None
    jungseong: int | None = None
    jongseong: int | None = None


class Jamo(Protocol):
    @property
    def codepoint(self) -> JamoCodePoint: ...


@dataclass(frozen=True)
class SimpleJamo:
    codepoint: JamoCodePoint
    compat_codepoint: int
    qwerty: tuple[int, ...]


@dataclass(frozen=True)
class CompoundJamo:
    codepoint: JamoCodePoint
    split: tuple[SimpleJamo, SimpleJamo]
