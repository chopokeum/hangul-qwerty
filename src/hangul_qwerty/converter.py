import unicodedata

from .combiner import combine_hangul
from .keymap import JAMO_TO_QWERTY, QWERTY_TO_COMPAT


def ko_to_en(text: str) -> str:
    nfd = unicodedata.normalize("NFD", text)

    return "".join(
        chr(codepoint)
        for char in nfd
        for codepoint in JAMO_TO_QWERTY.get(ord(char), [ord(char)])
    )


def en_to_ko(text: str) -> str:
    return combine_hangul([
        QWERTY_TO_COMPAT.get(ord(char), ord(char))
        for char in text
    ])
