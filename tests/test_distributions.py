
import pytest
from statistics_toolkit.distributions import (
    calculate_z_score,
    probability_above,
    probability_below,
    probability_between,
)


def test_calculate_z_score():
    assert calculate_z_score(90, 75, 10) == 1.5


def test_probability_below():
    assert probability_below(115, 100, 15) == pytest.approx(0.8413, abs=0.0001)


def test_probability_above():
    assert probability_above(85, 100, 15) == pytest.approx(0.8413, abs=0.0001)


def test_probability_between():
    assert probability_between(85, 115, 100, 15) == pytest.approx(0.6827, abs=0.0001)


def test_invalid_standard_deviation():
    with pytest.raises(ValueError):
        calculate_z_score(90, 75, 0)
