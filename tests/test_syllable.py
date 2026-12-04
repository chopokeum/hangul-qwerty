import pytest

from hangul_qwerty.syllable import (
    Syllable,
    find_choseong,
    find_jongseong,
    find_jungseong,
)

from .utils import nfd


# ------------------------------------------------------------------------------
# find_*
# ------------------------------------------------------------------------------
def test_find_choseong_for_all(all_simple_choseong):
    codepoint = ord(all_simple_choseong)
    jamo = find_choseong(codepoint)
    assert jamo is not None and jamo.compat_codepoint == codepoint


def test_find_choseong_rejects_vowel(random_simple_jungseong):
    codepoint = ord(random_simple_jungseong)
    jamo = find_choseong(codepoint)
    assert jamo is None


def test_find_jungseong_for_all(all_simple_jungseong):
    codepoint = ord(all_simple_jungseong)
    jamo = find_jungseong(codepoint)
    assert jamo is not None and jamo.compat_codepoint == codepoint


def test_find_jungseong_rejects_compound(random_compound_jungseong):
    codepoint = ord(random_compound_jungseong)
    jamo = find_jungseong(codepoint)
    assert jamo is None


def test_find_jongseong_for_all(all_simple_jongseong):
    codepoint = ord(all_simple_jongseong)
    jamo = find_jongseong(codepoint)
    assert jamo is not None and jamo.compat_codepoint == codepoint


@pytest.mark.parametrize("char", list("ㄸㅃㅉ"))
def test_find_jongseong_rejects_tense_consonants(char):
    codepoint = ord(char)
    jamo = find_jongseong(codepoint)
    assert jamo is None


# ==============================================================================
# Syllable
# ==============================================================================
class TestSyllable:
    # --------------------------------------------------------------------------
    # is_composable / __str__
    # --------------------------------------------------------------------------
    def test_empty_syllable_is_not_composable(self):
        syllable = Syllable()
        assert syllable.is_composable() is False
        assert str(syllable) == ""

    def test_choseong_only_is_not_composable(self, random_simple_choseong):
        syllable = Syllable()
        syllable.try_set_choseong(ord(random_simple_choseong))
        assert syllable.is_composable() is False
        assert str(syllable) == ""

    def test_jungseong_only_is_not_composable(self, random_simple_jungseong):
        syllable = Syllable()
        syllable.try_set_jungseong(ord(random_simple_jungseong))
        assert not syllable.is_composable()
        assert str(syllable) == ""

    def test_choseong_and_jungseong(self):
        assert str(self.build("ㄷ", "ㅗ")) == nfd("도")

    def test_with_jongseong(self):
        assert str(self.build("ㄷ", "ㅗ", "ㄴ")) == nfd("돈")

    # --------------------------------------------------------------------------
    # try_set_*
    # --------------------------------------------------------------------------
    def test_try_set_choseong_failure(self):
        syllable = Syllable()
        assert syllable.try_set_choseong(ord("ㅏ")) is False

    def test_try_set_jungseong_failure(self):
        syllable = Syllable()
        assert syllable.try_set_jungseong(ord("ㄱ")) is False

    def test_try_set_jongseong_failure(self):
        syllable = Syllable()
        assert syllable.try_set_jongseong(ord("ㅏ")) is False
        assert syllable.try_set_jongseong(ord("ㅃ")) is False

    # --------------------------------------------------------------------------
    # try_combine_jungseong
    # --------------------------------------------------------------------------
    @pytest.mark.parametrize(
        "choseong, first, second, expected",
        [
            ("ㄱ", "ㅗ", "ㅏ", "과"),
            ("ㅇ", "ㅗ", "ㅐ", "왜"),
            ("ㅅ", "ㅗ", "ㅣ", "쇠"),
            ("ㄱ", "ㅜ", "ㅓ", "궈"),
            ("ㅇ", "ㅜ", "ㅔ", "웨"),
            ("ㅅ", "ㅜ", "ㅣ", "쉬"),
            ("ㅎ", "ㅡ", "ㅣ", "희"),
        ],
    )
    def test_combine_jungseong_all(self, choseong, first, second, expected):
        syllable = self.build(choseong, first)
        assert syllable.try_combine_jungseong(ord(second)) is True
        assert str(syllable) == nfd(expected)

    @pytest.mark.parametrize(
        "first,second",
        [
            ("ㅏ", "ㅣ"),
            ("ㅗ", "ㅓ"),
            ("ㅜ", "ㅏ"),
            ("ㅑ", "ㅣ"),
            ("ㅕ", "ㅣ"),
            ("ㅡ", "ㅡ"),
        ],
    )
    def test_combine_jungseong_invalid_pairs(self, first, second):
        syllable = self.build("ㄱ", first)
        before = str(syllable)
        assert syllable.try_combine_jungseong(ord(second)) is False
        assert str(syllable) == before

    def test_combine_jungseong_with_consonant_fails(self):
        syllable = self.build("ㄱ", "ㅗ")
        assert syllable.try_combine_jungseong(ord("ㄱ")) is False
        assert str(syllable) == nfd("고")

    def test_combine_jungseong_twice_fails(self):
        syllable = self.build("ㄱ", "ㅗ")
        assert syllable.try_combine_jungseong(ord("ㅏ"))
        assert syllable.try_combine_jungseong(ord("ㅣ")) is False
        assert str(syllable) == nfd("과")

    def test_combine_jungseong_without_jungseong_fails(self):
        syllable = Syllable()
        syllable.try_set_choseong(ord("ㄱ"))
        assert syllable.try_combine_jungseong(ord("ㅏ")) is False

    # --------------------------------------------------------------------------
    # try_combine_jongseong
    # --------------------------------------------------------------------------
    @pytest.mark.parametrize(
        "first, second, expected",
        [
            ("ㄱ", "ㅅ", "갃"),
            ("ㄴ", "ㅈ", "갅"),
            ("ㄴ", "ㅎ", "갆"),
            ("ㄹ", "ㄱ", "갉"),
            ("ㄹ", "ㅁ", "갊"),
            ("ㄹ", "ㅂ", "갋"),
            ("ㄹ", "ㅅ", "갌"),
            ("ㄹ", "ㅌ", "갍"),
            ("ㄹ", "ㅍ", "갎"),
            ("ㄹ", "ㅎ", "갏"),
            ("ㅂ", "ㅅ", "값"),
        ],
    )
    def test_combine_jongseong_all(self, first, second, expected):
        syllable = self.build("ㄱ", "ㅏ", first)
        assert syllable.try_combine_jongseong(ord(second)) is True
        assert str(syllable) == nfd(expected)

    @pytest.mark.parametrize(
        "first, second",
        [
            ("ㄱ", "ㄱ"),
            ("ㅅ", "ㅅ"),
            ("ㅅ", "ㄱ"),
            ("ㄹ", "ㄴ"),
            ("ㅂ", "ㅂ"),
            ("ㄹ", "ㄸ"),
        ],
    )
    def test_combine_jongseong_invalid_pairs(self, first, second):
        syllable = self.build("ㄱ", "ㅏ", first)
        before = str(syllable)
        assert syllable.try_combine_jongseong(ord(second)) is False
        assert str(syllable) == before

    def test_combine_jongseong_with_vowel_fails(self):
        syllable = self.build("ㄱ", "ㅏ", "ㄹ")
        assert syllable.try_combine_jongseong(ord("ㅏ")) is False
        assert str(syllable) == nfd("갈")

    def test_combine_jongseong_twice_fails(self):
        syllable = self.build("ㄱ", "ㅏ", "ㄹ")
        assert syllable.try_combine_jongseong(ord("ㅂ"))
        assert syllable.try_combine_jongseong(ord("ㅅ")) is False
        assert str(syllable) == nfd("갋")

    def test_combine_jongseong_without_jongseong_fails(self):
        syllable = self.build("ㄱ", "ㅏ")
        assert syllable.try_combine_jongseong(ord("ㄱ")) is False
        assert str(syllable) == nfd("가")

    # --------------------------------------------------------------------------
    # pop_jongseong
    # --------------------------------------------------------------------------
    def test_pop_jongseong_none(self):
        syllable = self.build("ㄱ", "ㅏ")
        assert syllable.pop_jongseong() is None
        assert str(syllable) == nfd("가")

    def test_pop_simple_jongseong(self):
        syllable = self.build("ㄱ", "ㅏ", "ㄴ")
        popped = syllable.pop_jongseong()
        assert popped is not None
        assert popped.compat_codepoint == ord("ㄴ")
        assert str(syllable) == nfd("가")
        assert syllable.pop_jongseong() is None

    def test_pop_double_consonant_jongseong_moves_whole(self):
        # 'ㅆ'은 복합 자음이 아니므로 통째로 분리된다. (있 + ㅓ → 이써)
        syllable = self.build("ㅇ", "ㅣ", "ㅆ")
        popped = syllable.pop_jongseong()
        assert popped is not None
        assert popped.compat_codepoint == ord("ㅆ")
        assert str(syllable) == nfd("이")

    @pytest.mark.parametrize(
        "first, second, remain",
        [
            ("ㄹ", "ㄱ", "갈"),
            ("ㅂ", "ㅅ", "갑"),
            ("ㄴ", "ㅎ", "간"),
            ("ㄱ", "ㅅ", "각"),
        ],
    )
    def test_pop_compound_jongseong_splits_last_consonant(self, first, second, remain):
        # 첫 번째 자음을 종성으로 갖는 음절을 생성한다.
        syllable = self.build("ㄱ", "ㅏ", first)

        # 두 번째 자음을 추가하여 복합 종성을 만든다.
        syllable.try_combine_jongseong(ord(second))

        # 복합 종성에서 마지막 자음을 분리한다.
        popped = syllable.pop_jongseong()

        # 분리된 자음이 두 번째 자음인지 확인한다.
        assert popped is not None
        assert popped.compat_codepoint == ord(second)

        # 첫 번째 자음이 남아 있는지 확인한다.
        assert str(syllable) == nfd(remain)

        # 남은 단일 종성도 다시 분리할 수 있는지 확인한다.
        popped = syllable.pop_jongseong()
        assert popped is not None
        assert popped.compat_codepoint == ord(first)

        # 더 이상 분리할 종성이 없는지 확인한다.
        assert syllable.pop_jongseong() is None

    @staticmethod
    def build(choseong: str, jungseong: str, jongseong: str | None = None) -> Syllable:
        syllable = Syllable()
        assert syllable.try_set_choseong(ord(choseong))
        assert syllable.try_set_jungseong(ord(jungseong))
        if jongseong:
            assert syllable.try_set_jongseong(ord(jongseong))
        return syllable
