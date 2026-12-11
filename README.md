# hangul-qwerty: 한/영타 변환기

[![Coverage](https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/chopokeum/5b6ae5c9433493a6fde1827bd8df0916/raw/hangul-qwerty-code-coverage-badge.json)](https://gist.githubusercontent.com/chopokeum/5b6ae5c9433493a6fde1827bd8df0916)
[![pypi](https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/chopokeum/11694174fcb07be5b881191ef169cb32/raw/hangul-qwerty-pypi-badge.json)](https://pypi.python.org/pypi/hangul-qwerty)

영문 자판으로 잘못 입력된 한글, 또는 한글 자판으로 잘못 입력된 영문을 변환하는 라이브러리입니다.

**두벌식 자판**만 지원합니다.

 <img src="https://upload.wikimedia.org/wikipedia/commons/1/1d/KB_South_Korea.svg" width="600">

## 설치

```
pip install hangul-qwerty
```

## 함수

### en_to_ko

영문 자판으로 입력한 텍스트를 한글로 변환합니다.

```python
>>> import hangul_qwerty
>>> hangul_qwerty.en_to_ko("wjfmf Qhqdkwntpdy")
'저를 뽑아주세요'
```

### ko_to_en

한글 자판으로 입력한 텍스트를 영문으로 변환합니다.

```python
>>> import hangul_qwerty
>>> hangul_qwerty.ko_to_en("ㅛㅐㅕ 놰ㅕㅣㅇ ㅗㅑㄱㄷ ㅡㄷ!")
'you should hire me!'
```

## 변환 방식

### 한글 음절의 구성

한글은 초성(choseong), 중성(jungseong), 종성(jongseong)을 조합하여 하나의 음절(syllable)을 구성하는 문자 체계입니다.

각 구성 요소는 다음과 같습니다.

> - 초성(자음, 19개): ㄱ ㄲ ㄴ ㄷ ㄸ ㄹ ㅁ ㅂ ㅃ ㅅ ㅆ ㅇ ㅈ ㅉ ㅊ ㅋ ㅌ ㅍ ㅎ
> - 중성(모음, 21개): ㅏ ㅐ ㅑ ㅒ ㅓ ㅔ ㅕ ㅖ ㅗ ㅘ ㅙ ㅚ ㅛ ㅜ ㅝ ㅞ ㅟ ㅠ ㅡ ㅢ ㅣ
> - 종성(받침, 27개): ㄱ ㄲ ㄳ ㄴ ㄵ ㄶ ㄷ ㄹ ㄺ ㄻ ㄼ ㄽ ㄾ ㄿ ㅀ ㅁ ㅂ ㅄ ㅅ ㅆ ㅇ ㅈ ㅊ ㅋ ㅌ ㅍ ㅎ

#### 음절 구성 규칙

- 모든 완성형 한글 음절은 초성과 중성을 반드시 포함합니다.
- 종성은 선택적으로 포함할 수 있으며, 종성이 없는 음절도 유효합니다.
- 중성에는 단순 모음뿐만 아니라 복합 모음(예: 'ㅘ')이 올 수 있습니다.
- 종성에는 단순 자음뿐만 아니라 복합 자음(예: 'ㄳ')이 올 수 있습니다.
- 초성으로 사용할 수 있는 자음 중 'ㄸ', 'ㅃ', 'ㅉ'은 종성으로 사용할 수 없습니다.

### 자모 ↔ 영문 키 매핑

두벌식에서 Shift를 눌러 입력하는 자모는 다음 7개입니다.

| 자모 | ㄲ | ㄸ | ㅃ | ㅆ | ㅉ | ㅒ | ㅖ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 영문 키 | R | E | Q | T | W | O | P |

- 쌍자음('ㄲ', 'ㄸ', 'ㅃ', 'ㅆ', 'ㅉ')은 키 하나로 입력하므로 복합 자음으로 보지 않습니다.
- 'ㅒ', 'ㅖ'도 키 하나로 입력하므로 복합 모음으로 보지 않습니다.
- 나머지 자모는 Shift를 눌러도 같은 자모가 입력되므로, 영문 소문자와 대문자에 모두 매핑됩니다. 

### 한글 단어 조합 규칙

한글 변환 과정에서는 문자열의 각 문자를 순서대로 처리합니다.

- 새로운 음절을 조합하는 과정에서 초성에 해당하는 자음 없이 모음이 이어지면, 이전 음절에 종성이 있는지 확인합니다.    
  종성이 있다면 해당 종성을 분리하여 다음 음절의 초성으로 사용합니다.
- 중성인 경우 복합 모음 조합이 가능한지 확인합니다.
- 종성인 경우 복합 자음 조합이 가능한지 확인합니다.

**[ 예시 ]**
```
[ ㅊ ㅜ ㅣ ㅈ ㅜ ㄴ ]
>> ㅊ
>> 추
>> 취
>> 췾
>> 취주
>> 취준
```

## 같이 보기

- [한국어 어문 규범](https://korean.go.kr/kornorms/regltn/regltnView.do)
- [코드 포인트-로마자 기본(Basic Latin)](https://www.compart.com/en/unicode/block/U+0000)
- [코드 포인트-한글 자모(Hangul Jamo)](https://www.compart.com/en/unicode/block/U+1100)
- [코드 포인트-한글 호환 자모(Hangul Compatibility Jamo)](https://www.compart.com/en/unicode/block/U+3130)
