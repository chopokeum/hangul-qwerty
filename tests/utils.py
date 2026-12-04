import unicodedata

SIMPLE_CHOSEONG = list("ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ")
SIMPLE_JUNGSEONG = list("ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅛㅜㅠㅡㅣ")
SIMPLE_JONGSEONG = list("ㄱㄲㄴㄷㄹㅁㅂㅅㅆㅇㅈㅊㅋㅌㅍㅎ")
COMPOUND_JUNGSEONG = list("ㅘㅙㅚㅝㅞㅟㅢ")
COMPOUND_JONGSEONG = list("ㄳㄵㄶㄺㄻㄼㄽㄾㄿㅀㅄ")


def fmt_unicode(value: int) -> str:
    """Format a Unicode code point as U+XXXX."""
    return f"U+{value:04X}"


def nfd(unistr: str) -> str:
    return unicodedata.normalize("NFD", unistr)


def nfc(unistr: str) -> str:
    return unicodedata.normalize("NFC", unistr)
