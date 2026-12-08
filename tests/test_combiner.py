import pytest

from hangul_qwerty.combiner import combine_hangul

from .utils import nfc


def combine(chars: str) -> str:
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


# ------------------------------------------------------------------------------
# 기본 동작
# ------------------------------------------------------------------------------
def test_empty_input():
    assert combine_hangul([]) == ""


@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㄷㅗ", "도"),
        ("ㄷㅗㄴ", "돈"),
        ("ㅎㅏㄴㄱㅡㄹ", "한글"),
        ("ㅇㅏㄴㄴㅕㅇㅎㅏㅅㅔㅇㅛ", "안녕하세요"),
    ],
)
def test_basic_words(chars, expected):
    assert combine(chars) == expected


# ------------------------------------------------------------------------------
# 초성 + 중성 필수 (README: 음절 구성 규칙)
# ------------------------------------------------------------------------------
@pytest.mark.parametrize("chars", ["ㄱ", "ㄱㄴ", "ㄱㄴㄷ", "ㄲㄸ"])
def test_consonants_only_are_left_as_is(chars):
    assert combine(chars) == chars


@pytest.mark.parametrize("chars", ["ㅏ", "ㅏㅓ", "ㅣㅣ"])
def test_vowels_only_are_left_as_is(chars):
    assert combine(chars) == chars


def test_leading_vowel_then_syllable():
    assert combine("ㅏㄱㅏ") == "ㅏ가"


def test_trailing_consonant_becomes_jongseong():
    assert combine("ㄱㅏㄱ") == "각"


def test_consonant_after_jongseong_is_left_alone():
    assert combine("ㄱㅏㄱㄱ") == "각ㄱ"


# ------------------------------------------------------------------------------
# 종성 → 다음 음절 초성 이동 (README: 한글 단어 조합 규칙 1)
# ------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㄱㅏㄱㅏ", "가가"),
        ("ㅇㅓㄴㅓ", "어너"),
        ("ㅁㅏㄹㅣ", "마리"),
        ("ㄱㅏㄴㅏ", "가나"),
        ("ㅇㅣㅆㅓ", "이써"),
        ("ㄱㅏㄲㅏ", "가까"),
    ],
)
def test_jongseong_moves_to_next_choseong(chars, expected):
    assert combine(chars) == expected


@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㄷㅏㄹㄱㅣ", "달기"),
        ("ㄱㅏㅂㅅㅏ", "갑사"),
        ("ㅇㅣㄹㄱㅓ", "일거"),
        ("ㅇㅏㄴㅈㅏ", "안자"),
        ("ㅅㅣㄹㅎㅓ", "실허"),
    ],
)
def test_compound_jongseong_splits_on_next_vowel(chars, expected):
    assert combine(chars) == expected


def test_jongseong_moves_then_compound_vowel():
    assert combine("ㅇㅏㄹㅗㅏ") == "아롸"


# ------------------------------------------------------------------------------
# 복합 모음 (README: 한글 단어 조합 규칙 2)
# ------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㄱㅗㅏ", "과"),
        ("ㅇㅗㅐ", "왜"),
        ("ㅎㅗㅣ", "회"),
        ("ㅁㅜㅓ", "뭐"),
        ("ㄱㅜㅔ", "궤"),
        ("ㅇㅜㅣ", "위"),
        ("ㅇㅡㅣ", "의"),
    ],
)
def test_compound_jungseong(chars, expected):
    assert combine(chars) == expected


@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㄱㅏㅣ", "가ㅣ"),
        ("ㄱㅗㅓ", "고ㅓ"),
        ("ㄱㅗㅏㅣ", "과ㅣ"),
    ],
)
def test_invalid_compound_jungseong(chars, expected):
    assert combine(chars) == expected


def test_compound_jungseong_with_jongseong():
    assert combine("ㄱㅗㅏㅇ") == "광"
    assert combine("ㅂㅜㅔㄹㄱ") == "뷁"


# ------------------------------------------------------------------------------
# 복합 자음 (README: 한글 단어 조합 규칙 3)
# ------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㄱㅏㅂㅅ", "값"),
        ("ㄷㅏㄹㄱ", "닭"),
        ("ㅇㅏㄴㅈ", "앉"),
        ("ㅁㅏㄴㅎ", "많"),
        ("ㅅㅏㄹㅁ", "삶"),
        ("ㅂㅏㄹㅂ", "밟"),
        ("ㄱㅗㄹㅅ", "곬"),
        ("ㅎㅏㄹㅌ", "핥"),
        ("ㅇㅡㄹㅍ", "읊"),
        ("ㅅㅣㄹㅎ", "싫"),
        ("ㅅㅏㄱㅅ", "삯"),
    ],
)
def test_compound_jongseong(chars, expected):
    assert combine(chars) == expected


def test_no_triple_jongseong():
    assert combine("ㅂㅏㄹㅂㅅ") == "밟ㅅ"


@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㄱㅏㄱㄱ", "각ㄱ"),
        ("ㄱㅏㄹㄴ", "갈ㄴ"),
    ],
)
def test_invalid_compound_jongseong(chars, expected):
    assert combine(chars) == expected


@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㅇㅏㄸ", "아ㄸ"),
        ("ㅇㅏㅃ", "아ㅃ"),
        ("ㅇㅏㅉ", "아ㅉ"),
        ("ㅇㅏㄸㅏ", "아따"),
        ("ㅇㅏㅃㅏ", "아빠"),
        ("ㅇㅏㅉㅏ", "아짜"),
    ],
)
def test_tense_consonants_are_not_jongseong(chars, expected):
    assert combine(chars) == expected


# ------------------------------------------------------------------------------
# 한글 자모가 아닌 문자
# ------------------------------------------------------------------------------
@pytest.mark.parametrize(
    "chars",
    ["abc", "123", " ", "!@#", "\n", "가", "🌈✨🚀🌸☀️🎧🍀🦋💫🎉🐳🌻❤️‍🔥🎨🌙⭐️"],
)
def test_non_jamo_is_passed_through(chars):
    assert combine(chars) == chars


@pytest.mark.parametrize(
    "chars, expected",
    [
        ("ㅂㅕ ㄹㅣ", "벼 리"),
        ("ㅂㅕㄹ ㅣ", "별 ㅣ"),
        ("ㅂㅕ1ㄹㅣ", "벼1리"),
        ("ㅂ!ㅕ", "ㅂ!ㅕ"),
        ("ㅂㅕㄹ⭐️", "별⭐️"),
    ],
)
def test_mixed_with_non_jamo(chars, expected):
    assert combine(chars) == expected
