import random

import pytest

from .utils import (
    COMPOUND_JONGSEONG,
    COMPOUND_JUNGSEONG,
    SIMPLE_CHOSEONG,
    SIMPLE_JONGSEONG,
    SIMPLE_JUNGSEONG,
)


# ------------------------------------------------------------------------------
# 전체 자모 픽스처
# ------------------------------------------------------------------------------
@pytest.fixture(params=SIMPLE_CHOSEONG)
def all_simple_choseong(request):
    """모든 단순 초성 문자를 하나씩 제공한다."""
    return request.param


@pytest.fixture(params=SIMPLE_JUNGSEONG)
def all_simple_jungseong(request):
    """모든 단순 중성 문자를 하나씩 제공한다."""
    return request.param


@pytest.fixture(params=SIMPLE_JONGSEONG)
def all_simple_jongseong(request):
    """모든 단순 종성 문자를 하나씩 제공한다."""
    return request.param


@pytest.fixture(params=COMPOUND_JUNGSEONG)
def all_compound_jungseong(request):
    """모든 복합 중성 문자를 하나씩 제공한다."""
    return request.param


@pytest.fixture(params=COMPOUND_JONGSEONG)
def all_compound_jongseong(request):
    """모든 복합 종성 문자를 하나씩 제공한다."""
    return request.param


# ------------------------------------------------------------------------------
# 랜덤 자모 픽스처
# ------------------------------------------------------------------------------
@pytest.fixture(params=[random.choice(SIMPLE_CHOSEONG)])
def random_simple_choseong(request):
    """단순 초성 중 하나를 무작위로 골라 문자로 제공한다."""
    return request.param


@pytest.fixture(params=[random.choice(SIMPLE_JUNGSEONG)])
def random_simple_jungseong(request):
    """단순 중성 중 하나를 무작위로 골라 문자로 제공한다."""
    return request.param


@pytest.fixture(params=[random.choice(SIMPLE_JONGSEONG)])
def random_simple_jongseong(request):
    """단순 종성 중 하나를 무작위로 골라 문자로 제공한다."""
    return request.param


@pytest.fixture(params=[random.choice(COMPOUND_JUNGSEONG)])
def random_compound_jungseong(request):
    """복합 중성 중 하나를 무작위로 골라 문자로 제공한다."""
    return request.param


@pytest.fixture(params=[random.choice(COMPOUND_JONGSEONG)])
def random_compound_jongseong(request):
    """복합 종성 중 하나를 무작위로 골라 문자로 제공한다."""
    return request.param
