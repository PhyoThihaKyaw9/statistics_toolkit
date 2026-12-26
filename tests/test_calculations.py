
import pytest
from statistics_toolkit.calculations import (
    calculate_mean,
    calculate_median,
    calculate_variance,
)


def test_calculate_mean():
    assert calculate_mean([10, 20, 30]) == 20


def test_calculate_median():
    assert calculate_median([10, 20, 30, 40]) == 25


def test_calculate_variance():
    assert calculate_variance([10, 20, 30]) == pytest.approx(66.6666667)


def test_empty_dataset():
    with pytest.raises(ValueError):
        calculate_mean([])
