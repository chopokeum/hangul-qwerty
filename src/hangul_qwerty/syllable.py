from .jamo import CompoundJamo, Jamo, SimpleJamo
from .jamo_data import DOUBLE_JONGSEONG, DOUBLE_JUNGSEONG, SIMPLE_JAMOS

_JUNGSEONG_BY_PARTS = {dv.split: dv for dv in DOUBLE_JUNGSEONG}

_JONGSEONG_BY_PARTS = {dc.split: dc for dc in DOUBLE_JONGSEONG}


def find_choseong(compat_codepoint: int) -> SimpleJamo | None:
    """한글 호환 자모 코드 포인트에 해당하는 초성을 찾는다."""
    for jamo in SIMPLE_JAMOS:
        if (
                jamo.codepoint.choseong is not None
                and jamo.compat_codepoint == compat_codepoint
        ):
            return jamo

    return None


def find_jungseong(compat_codepoint: int) -> SimpleJamo | None:
    """한글 호환 자모 코드 포인트에 해당하는 중성을 찾는다."""
    for jamo in SIMPLE_JAMOS:
        if (
                jamo.codepoint.jungseong is not None
                and jamo.compat_codepoint == compat_codepoint
        ):
            return jamo

    return None


def find_jongseong(compat_codepoint: int) -> SimpleJamo | None:
    """한글 호환 자모 코드 포인트에 해당하는 종성을 찾는다."""
    for jamo in SIMPLE_JAMOS:
        if (
                jamo.codepoint.jongseong is not None
                and jamo.compat_codepoint == compat_codepoint
        ):
            return jamo

    return None


class Syllable:
    def __init__(self):
        self._choseong: Jamo | None = None
        self._jungseong: Jamo | None = None
        self._jongseong: Jamo | None = None

    def is_composable(self) -> bool:
        """필수 자모인 초성과 중성이 모두 설정되어 있는지 확인한다."""
        return self._choseong is not None and self._jungseong is not None

    def try_set_choseong(self, compat_codepoint: int) -> bool:
        self._choseong = find_choseong(compat_codepoint)
        return self._choseong is not None

    def try_set_jungseong(self, compat_codepoint: int) -> bool:
        self._jungseong = find_jungseong(compat_codepoint)
        return self._jungseong is not None

    def try_set_jongseong(self, compat_codepoint: int) -> bool:
        self._jongseong = find_jongseong(compat_codepoint)
        return self._jongseong is not None

    def try_combine_jungseong(self, compat_codepoint: int) -> bool:
        sub_jungseong = find_jungseong(compat_codepoint)
        if not sub_jungseong:
            return False

        if isinstance(self._jungseong, SimpleJamo):
            compound_jamo = _JUNGSEONG_BY_PARTS.get((self._jungseong, sub_jungseong))
            if compound_jamo:
                self._jungseong = compound_jamo
                return True

        return False

    def try_combine_jongseong(self, compat_codepoint: int) -> bool:
        sub_jongseong = find_jongseong(compat_codepoint)
        if not sub_jongseong:
            return False

        if isinstance(self._jongseong, SimpleJamo):
            compound_jamo = _JONGSEONG_BY_PARTS.get((self._jongseong, sub_jongseong))
            if compound_jamo:
                self._jongseong = compound_jamo
                return True

        return False

    def pop_jongseong(self) -> SimpleJamo | None:
        if self._jongseong is None:
            return None

        if isinstance(self._jongseong, SimpleJamo):
            consonant = self._jongseong
            self._jongseong = None
            return consonant

        if isinstance(self._jongseong, CompoundJamo):
            consonant = self._jongseong.split[1]
            self._jongseong = self._jongseong.split[0]
            return consonant

        return None

    def __str__(self) -> str:
        if not self.is_composable():
            return ""

        return "".join(
            chr(codepoint)
            for codepoint in (
                self._choseong.codepoint.choseong if self._choseong else None,
                self._jungseong.codepoint.jungseong if self._jungseong else None,
                self._jongseong.codepoint.jongseong if self._jongseong else None,
            )
            if codepoint is not None
        )
