import unicodedata

from .combiner import combine_hangul
from .keymap import JAMO_TO_QWERTY, QWERTY_TO_COMPAT


def en_to_ko(text: str) -> str:
    """영문 자판으로 입력한 텍스트를 한글로 변환합니다."""
    unistr = combine_hangul(
        [QWERTY_TO_COMPAT.get(ord(char), ord(char)) for char in text]
    )
    return unicodedata.normalize("NFC", unistr)


def ko_to_en(text: str) -> str:
    """한글 자판으로 입력한 텍스트를 영문으로 변환합니다."""
    nfd = unicodedata.normalize("NFD", text)

    return "".join(
        chr(codepoint)
        for char in nfd
        for codepoint in JAMO_TO_QWERTY.get(ord(char), [ord(char)])
    )
