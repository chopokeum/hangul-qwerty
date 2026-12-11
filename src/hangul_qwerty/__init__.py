"""hangul-qwerty: 한/영타 변환기."""

from importlib.metadata import version

from .converter import en_to_ko, ko_to_en

__version__ = version("hangul-qwerty")

__all__ = [
    "__version__",
    "en_to_ko",
    "ko_to_en",
]
