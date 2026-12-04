from .hangul_syllable import HangulSyllable


def combine_hangul(compat_codepoints: list[int]) -> str:
    index = 0
    result: list[int | HangulSyllable] = []

    while index < len(compat_codepoints):
        syllable = HangulSyllable()

        first = compat_codepoints[index]
        index += 1

        choseong_set = syllable.try_set_choseong(first)

        if (
                not choseong_set
                and syllable.try_set_jungseong(first)
                and result
                and isinstance(result[-1], HangulSyllable)
        ):
            consonant = result[-1].pop_jongseong()
            if consonant:
                choseong_set = syllable.try_set_choseong(consonant.compat_codepoint)

        if (
                choseong_set
                and not syllable.is_composable()
                and index < len(compat_codepoints)
                and syllable.try_set_jungseong(compat_codepoints[index])
        ):
            index += 1

        if not syllable.is_composable():
            result.append(first)
            continue

        if index < len(compat_codepoints) and syllable.try_combine_jungseong(compat_codepoints[index]):
            index += 1

        if index < len(compat_codepoints) and syllable.try_set_jongseong(compat_codepoints[index]):
            index += 1

        if index < len(compat_codepoints) and syllable.try_combine_jongseong(compat_codepoints[index]):
            index += 1

        result.append(syllable)

    return "".join(str(v) if isinstance(v, HangulSyllable) else chr(v) for v in result)
