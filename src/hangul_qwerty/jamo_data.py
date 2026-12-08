from .jamo import CompoundJamo, JamoCodePoint, SimpleJamo

# ==============================================================================
# 단순 자모 (Simple Jamo)
# ==============================================================================

# ------------------------------------------------------------------------------
# 단순 자음 (19개)
# ------------------------------------------------------------------------------
_Kiyeok = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1100, jongseong=0x11A8),
    compat_codepoint=0x3131,
    qwerty=(0x72,)
)
_Ssangkiyeok = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1101, jongseong=0x11A9),
    compat_codepoint=0x3132,
    qwerty=(0x52,)
)
_Nieun = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1102, jongseong=0x11AB),
    compat_codepoint=0x3134,
    qwerty=(0x73, 0x53,)
)
_Tikeut = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1103, jongseong=0x11AE),
    compat_codepoint=0x3137,
    qwerty=(0x65,)
)
_Ssangtikeut = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1104),
    compat_codepoint=0x3138,
    qwerty=(0x45,)
)
_Rieul = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1105, jongseong=0x11AF),
    compat_codepoint=0x3139,
    qwerty=(0x66, 0x46,)
)
_Mieum = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1106, jongseong=0x11B7),
    compat_codepoint=0x3141,
    qwerty=(0x61, 0x41,)
)
_Pieup = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1107, jongseong=0x11B8),
    compat_codepoint=0x3142,
    qwerty=(0x71,)
)
_Ssangpieup = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1108),
    compat_codepoint=0x3143,
    qwerty=(0x51,)
)
_Sios = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1109, jongseong=0x11BA),
    compat_codepoint=0x3145,
    qwerty=(0x74,)
)
_Ssangsios = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x110A, jongseong=0x11BB),
    compat_codepoint=0x3146,
    qwerty=(0x54,)
)
_Ieung = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x110B, jongseong=0x11BC),
    compat_codepoint=0x3147,
    qwerty=(0x64, 0x44,)
)
_Cieuc = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x110C, jongseong=0x11BD),
    compat_codepoint=0x3148,
    qwerty=(0x77,)
)
_Ssangcieuc = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x110D),
    compat_codepoint=0x3149,
    qwerty=(0x57,)
)
_Chieuch = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x110E, jongseong=0x11BE),
    compat_codepoint=0x314A,
    qwerty=(0x63, 0x43,)
)
_Khieukh = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x110F, jongseong=0x11BF),
    compat_codepoint=0x314B,
    qwerty=(0x7A, 0x5A,)
)
_Thieuth = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1110, jongseong=0x11C0),
    compat_codepoint=0x314C,
    qwerty=(0x78, 0x58,)
)
_Phieuph = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1111, jongseong=0x11C1),
    compat_codepoint=0x314D,
    qwerty=(0x76, 0x56,)
)
_Hieuh = SimpleJamo(
    codepoint=JamoCodePoint(choseong=0x1112, jongseong=0x11C2),
    compat_codepoint=0x314E,
    qwerty=(0x67, 0x47,)
)

# ------------------------------------------------------------------------------
# 단순 모음 (14개)
# ------------------------------------------------------------------------------
_A = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1161), compat_codepoint=0x314F, qwerty=(0x6B, 0x4B,))
_Ae = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1162), compat_codepoint=0x3150, qwerty=(0x6F,))
_Ya = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1163), compat_codepoint=0x3151, qwerty=(0x69, 0x49,))
_Yae = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1164), compat_codepoint=0x3152, qwerty=(0x4F,))
_Eo = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1165), compat_codepoint=0x3153, qwerty=(0x6A, 0x4A,))
_E = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1166), compat_codepoint=0x3154, qwerty=(0x70,))
_Yeo = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1167), compat_codepoint=0x3155, qwerty=(0x75, 0x55,))
_Ye = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1168), compat_codepoint=0x3156, qwerty=(0x50,))
_O = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1169), compat_codepoint=0x3157, qwerty=(0x68, 0x48,))
_Yo = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x116D), compat_codepoint=0x315B, qwerty=(0x79, 0x59,))
_U = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x116E), compat_codepoint=0x315C, qwerty=(0x6E, 0x4E,))
_Yu = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1172), compat_codepoint=0x3160, qwerty=(0x62, 0x42,))
_Eu = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1173), compat_codepoint=0x3161, qwerty=(0x6D, 0x4D,))
_I = SimpleJamo(codepoint=JamoCodePoint(jungseong=0x1175), compat_codepoint=0x3163, qwerty=(0x6C, 0x4C,))

SIMPLE_JAMOS = [
    # 자음
    _Kiyeok, _Ssangkiyeok, _Nieun, _Tikeut, _Ssangtikeut,
    _Rieul, _Mieum, _Pieup, _Ssangpieup, _Sios,
    _Ssangsios, _Ieung, _Cieuc, _Ssangcieuc, _Chieuch,
    _Khieukh, _Thieuth, _Phieuph, _Hieuh,

    # 모음
    _A, _Ae, _Ya, _Yae, _Eo,
    _E, _Yeo, _Ye, _O, _Yo,
    _U, _Yu, _Eu, _I,
]

# ==============================================================================
# 복합 자모
# ==============================================================================
# 복합 모음 (중성)
DOUBLE_JUNGSEONG: list[CompoundJamo] = [
    CompoundJamo(codepoint=JamoCodePoint(jungseong=0x116A), compat_codepoint=0x3158, split=(_O, _A,)),
    CompoundJamo(codepoint=JamoCodePoint(jungseong=0x116B), compat_codepoint=0x3159, split=(_O, _Ae,)),
    CompoundJamo(codepoint=JamoCodePoint(jungseong=0x116C), compat_codepoint=0x315A, split=(_O, _I,)),
    CompoundJamo(codepoint=JamoCodePoint(jungseong=0x116F), compat_codepoint=0x315D, split=(_U, _Eo,)),
    CompoundJamo(codepoint=JamoCodePoint(jungseong=0x1170), compat_codepoint=0x315E, split=(_U, _E,)),
    CompoundJamo(codepoint=JamoCodePoint(jungseong=0x1171), compat_codepoint=0x315F, split=(_U, _I,)),
    CompoundJamo(codepoint=JamoCodePoint(jungseong=0x1174), compat_codepoint=0x3162, split=(_Eu, _I,)),
]

# 복합 자음 (종성)
DOUBLE_JONGSEONG = [
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11AA), compat_codepoint=0x3133, split=(_Kiyeok, _Sios,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11AC), compat_codepoint=0x3135, split=(_Nieun, _Cieuc,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11AD), compat_codepoint=0x3136, split=(_Nieun, _Hieuh,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11B0), compat_codepoint=0x313A, split=(_Rieul, _Kiyeok,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11B1), compat_codepoint=0x313B, split=(_Rieul, _Mieum,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11B2), compat_codepoint=0x313C, split=(_Rieul, _Pieup,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11B3), compat_codepoint=0x313D, split=(_Rieul, _Sios,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11B4), compat_codepoint=0x313E, split=(_Rieul, _Thieuth,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11B5), compat_codepoint=0x313F, split=(_Rieul, _Phieuph,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11B6), compat_codepoint=0x3140, split=(_Rieul, _Hieuh,)),
    CompoundJamo(codepoint=JamoCodePoint(jongseong=0x11B9), compat_codepoint=0x3144, split=(_Pieup, _Sios,)),
]
