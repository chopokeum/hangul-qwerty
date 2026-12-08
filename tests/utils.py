import unicodedata


# NFD - 정준 분해
# 각 문자를 분해된 형식으로 변환합니다.
def nfd(unistr: str) -> str:
    return unicodedata.normalize("NFD", unistr)


# NFC
# (먼저 정준 분해를 적용한 다음,) 미리 결합한 문자로 다시 조합합니다.
def nfc(unistr: str) -> str:
    return unicodedata.normalize("NFC", unistr)
