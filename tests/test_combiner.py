import pytest

from hangul_qwerty.combiner import combine_hangul

from .utils import nfc


def combine(chars: str) -> str:
    """호환 자모 문자열을 조합하고 완성형(NFC)으로 정규화한다."""
    return nfc(combine_hangul([ord(c) for c in chars]))


# ------------------------------------------------------------------------------
# README 예시: [ ㅊ ㅜ ㅣ ㅈ ㅜ ㄴ ]
# ------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㅊ", "ㅊ"),
        ("ㅊㅜ", "추"),
        ("ㅊㅜㅣ", "취"),
        ("ㅊㅜㅣㅈ", "췾"),
        ("ㅊㅜㅣㅈㅜ", "취주"),
        ("ㅊㅜㅣㅈㅜㄴ", "취준"),
    ],
)
def test_readme_example_step_by_step(chars, expected):
    assert combine(chars) == expected
