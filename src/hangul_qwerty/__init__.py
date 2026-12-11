"""hangul-qwerty: 한/영타 변환기."""

from importlib.metadata import PackageNotFoundError, version

from .converter import en_to_ko, ko_to_en

try:
    __version__ = version("hangul-qwerty")
except PackageNotFoundError:
    __version__ = "unknown"

__all__ = [
    "__version__",
    "en_to_ko",
    "ko_to_en",
]
