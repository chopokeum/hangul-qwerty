from .jamo import Jamo
from .jamo_data import DOUBLE_JONGSEONG, DOUBLE_JUNGSEONG, SIMPLE_JAMOS

JAMO_TO_QWERTY: dict[int, list[int]] = {
    # ==============================================================================
    # 한글 자모(Hangul Jamo)
    # ==============================================================================
    # ------------------------------------------------------------------------------
    # 초성
    # ------------------------------------------------------------------------------
    **{
        jamo.codepoint.choseong: [jamo.qwerty[0]]
        for jamo in SIMPLE_JAMOS
        if jamo.codepoint.choseong is not None
    },
    # ------------------------------------------------------------------------------
    # 중성
    # ------------------------------------------------------------------------------
    **{
        jamo.codepoint.jungseong: [jamo.qwerty[0]]
        for jamo in SIMPLE_JAMOS
        if jamo.codepoint.jungseong is not None
    },
    **{
        compound_jamo.codepoint.jungseong: [
            vowel.qwerty[0] for vowel in compound_jamo.split
        ]
        for compound_jamo in DOUBLE_JUNGSEONG
    },
    # ------------------------------------------------------------------------------
    # 종성
    # ------------------------------------------------------------------------------
    **{
        jamo.codepoint.jongseong: [jamo.qwerty[0]]
        for jamo in SIMPLE_JAMOS
        if jamo.codepoint.jongseong is not None
    },
    **{
        compound_jamo.codepoint.jongseong: [
            consonant.qwerty[0] for consonant in compound_jamo.split
        ]
        for compound_jamo in DOUBLE_JONGSEONG
    },
    # ==============================================================================
    # 한글 호환 자모(Hangul Compatibility Jamo)
    # ==============================================================================
    **{jamo.compat_codepoint: [jamo.qwerty[0]] for jamo in SIMPLE_JAMOS},
    **{
        compound_jamo.compat_codepoint: [
            vowel.qwerty[0] for vowel in compound_jamo.split
        ]
        for compound_jamo in DOUBLE_JUNGSEONG
    },
    **{
        compound_jamo.compat_codepoint: [
            consonant.qwerty[0] for consonant in compound_jamo.split
        ]
        for compound_jamo in DOUBLE_JONGSEONG
    },
}

QWERTY_TO_COMPAT: dict[int, int] = {
    qwerty: jamo.compat_codepoint for jamo in SIMPLE_JAMOS for qwerty in jamo.qwerty
}

COMPAT_TO_JAMO: dict[int, Jamo] = {jamo.compat_codepoint: jamo for jamo in SIMPLE_JAMOS}
