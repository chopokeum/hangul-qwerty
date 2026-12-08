import pytest

from hangul_qwerty.converter import en_to_ko, ko_to_en

from .utils import nfd


# ==============================================================================
# en_to_ko
# ==============================================================================
@pytest.mark.parametrize(
    "text, expected",
    [
        (
            "tksrltmfr qkxajfldpsms shfks ehdqorRhcdl ghkfWkr vldj dlTdjTek.",
            "산기슭 밭머리에는 노란 동백꽃이 활짝 피어 있었다.",
        ),
        (
            "sksms dlfdmf gkek akfrh Rhcqkx rmscjdp dkswdk wkatl qkfkadmf ThldjTek.",
            "나는 일을 하다 말고 꽃밭 근처에 앉아 잠시 바람을 쐬었다.",
        ),
        (
            "djeltjsrk ekfr dnsms thflrk emfflrh, Ektmgks qhaqkfkadl qnfdjdhkTek.",
            "어디선가 닭 우는 소리가 들리고, 따스한 봄바람이 불어왔다.",
        ),
        (
            "rmEo wjakscltj wjatnsdlrk skfmf qkfkqhau dntrh dlTdjTek.",
            "그때 저만치서 점순이가 나를 바라보며 웃고 있었다.",
        ),
        (
            "sksms rhosgl ahfms cjr rhrofmf ehffuTwlaks, akdma gksrntjrdl wkRnaks rkswlfrjfuTek.",
            "나는 괜히 모른 척 고개를 돌렸지만, 마음 한구석이 자꾸만 간질거렸다.",
        ),
        (
            "qhaskfdml gottkfcjfja EkEmtgkrh gidrmtgks ehdqorRhc soatork dhs emfvksdp rkemr vjwuTek.",
            "봄날의 햇살처럼 따뜻하고 향긋한 동백꽃 냄새가 온 들판에 가득 퍼졌다.",
        ),
    ],
)
def test_en_to_ko_sentences(text, expected):
    assert en_to_ko(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Rk", "까"),
        ("Ek", "따"),
        ("Qk", "빠"),
        ("Tk", "싸"),
        ("Wk", "짜"),
        ("dO", "얘"),
        ("dP", "예"),
    ],
)
def test_en_to_ko_shift_keys(text, expected):
    assert en_to_ko(text) == expected


@pytest.mark.parametrize("text", ["ajfnskan", "djajslskf"])
def test_en_to_ko_case_insensitive_for_non_shift_keys(text):
    upper = text.upper()
    assert not set(upper) & set("REQTWOP")
    assert en_to_ko(upper) == en_to_ko(text)


@pytest.mark.parametrize(
    "text, expected",
    [
        ("RkRek", "깎다"),
        ("dlTek", "있다"),
    ],
)
def test_en_to_ko_double_consonant_jongseong(text, expected):
    assert en_to_ko(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("dkE", "아ㄸ"),
        ("dkQ", "아ㅃ"),
        ("dkW", "아ㅉ"),
    ],
)
def test_en_to_ko_tense_consonant_not_jongseong(text, expected):
    assert en_to_ko(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("dkswek", "앉다"),
        ("aksgek", "많다"),
        ("dlfrek", "읽다"),
        ("tkfaek", "삶다"),
        ("sjfqek", "넓다"),
        ("dhlrhft", "외곬"),
        ("gkfxek", "핥다"),
        ("dmfvek", "읊다"),
        ("tlfgek", "싫다"),
        ("djqtek", "없다"),
    ],
)
def test_en_to_ko_compound_jongseong(text, expected):
    assert en_to_ko(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("e", "ㄷ"),
        ("h", "ㅗ"),
        ("ee", "ㄷㄷ"),
    ],
)
def test_en_to_ko_incomplete_input(text, expected):
    assert en_to_ko(text) == expected


@pytest.mark.parametrize(
    "text",
    ["", "123", "!@#$%^&*()", "   ", "\n\t", "🦋💫🎉🐳🌻❤️‍🔥🎨🌙⭐️"],
)
def test_en_to_ko_non_letters_unchanged(text):
    assert en_to_ko(text) == text


@pytest.mark.parametrize(
    "text, expected",
    [
        ("gksrmf 123", "한글 123"),
        ("dkssud, tptkd!", "안녕, 세상!"),
        ("rk^^", "가^^"),
        ("한글 gksrmf", "한글 한글"),
    ],
)
def test_en_to_ko_mixed(text, expected):
    assert en_to_ko(text) == expected


def test_calls_are_stateless():
    # 이전 호출의 미완성 입력이 다음 호출로 이어지지 않는다.
    assert en_to_ko("e") == "ㄷ"
    assert en_to_ko("h") == "ㅗ"
    assert en_to_ko("s") == "ㄴ"
    assert en_to_ko("ehs") == "돈"


# ==============================================================================
# ko_to_en
# ==============================================================================
@pytest.mark.parametrize(
    "text, expected",
    [
        (
            "쏟 벼ㅑ차 ㅠ개주 랱 ㅓㅕㅡㅔㄴ ㅐㅍㄷㄱ 솓 ㅣㅁ쿄 앻.",
            "The quick brown fox jumps over the lazy dog.",
        ),
        (
            "ㅣㅑㄹㄷ ㅑㄴ ㅁ ㅓㅐㅕ구됴, ㅜㅐㅅ ㅁ ㅇㄷㄴ샤ㅜㅁ샤ㅐㅜ.",
            "life is a journey, not a destination.",
        ),
        (
            "ㅑ ㅣㅐㅍㄷ ㅣㄷㅁ구ㅑㅜㅎ ㅜㄷㅈ 소ㅑㅜㅎㄴ 뭉 내ㅣ퍄ㅜㅎ ㅑㅜㅅㄷㄱㄷㄴ샤ㅜㅎ ㅔ개ㅠㅣ든.",
            "i love learning new things and solving interesting problems.",
        ),
    ],
)
def test_ko_to_en_sentences(text, expected):
    assert ko_to_en(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("와", "dhk"),
        ("왜", "dho"),
        ("외", "dhl"),
        ("워", "dnj"),
        ("웨", "dnp"),
        ("위", "dnl"),
        ("의", "dml"),
    ],
)
def test_ko_to_en_compound_jungseong(text, expected):
    assert ko_to_en(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("값", "rkqt"),
        ("닭", "ekfr"),
        ("앉", "dksw"),
        ("많", "aksg"),
        ("삶", "tkfa"),
        ("밟", "qkfq"),
        ("곬", "rhft"),
        ("핥", "gkfx"),
        ("읊", "dmfv"),
        ("싫", "tlfg"),
        ("삯", "tkrt"),
    ],
)
def test_ko_to_en_compound_jongseong(text, expected):
    assert ko_to_en(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("ㄱ", "r"),
        ("ㅏ", "k"),
        ("ㄲ", "R"),
        ("ㅒ", "O"),
        ("ㅘ", "hk"),
        ("ㄳ", "rt"),
        ("ㄱㅘ", "rhk"),
    ],
)
def test_ko_to_en_compat_jamo(text, expected):
    assert ko_to_en(text) == expected


def test_ko_to_en_accepts_nfd_input():
    assert ko_to_en(nfd("한글")) == "gksrmf"


@pytest.mark.parametrize(
    "text",
    ["", "abc", "ABC", "123", "!@#", " \n", "🌈✨🚀🌸☀️🎧🍀"],
)
def test_ko_to_en_non_hangul_unchanged(text):
    assert ko_to_en(text) == text


def test_ko_to_en_mixed():
    assert ko_to_en("안녕하쎄요 a A b^^") == "dkssudgkTpdy a A b^^"


def test_all_standalone_compound_consonants_are_converted():
    assert ko_to_en("ㄳㄵㄶㄺㄻㄼㄽㄾㄿㅀㅄ") == "rtswsgfrfafqftfxfvfgqt"


# ==============================================================================
# 왕복 변환
# ==============================================================================
def test_roundtrip_all_syllables():
    """모든 완성형 음절(U+AC00–U+D7A3, 11,172자)이 왕복 변환된다."""
    syllables = (chr(cp) for cp in range(0xAC00, 0xD7A4))
    failures = [char for char in syllables if en_to_ko(ko_to_en(char)) != char]
    assert not failures, f"{len(failures)}개 실패: {''.join(failures[:20])}"


@pytest.mark.parametrize(
    "text, expected",
    [
        ("ㄳ", "ㄱㅅ"),
        ("ㄻ", "ㄹㅁ"),
        ("ㅘ", "ㅗㅏ"),
        ("ㅢ", "ㅡㅣ"),
    ],
)
def test_standalone_compound_jamo_are_not_recombined(text, expected):
    # 단독 겹자모는 음절 없이 다시 합쳐지지 않고 낱자로 남는다.
    assert en_to_ko(ko_to_en(text)) == expected
