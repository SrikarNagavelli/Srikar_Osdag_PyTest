import pytest
from osdag_core.calculations import (
    calculate_area,
    calculate_force,
    is_valid_section
)

def test_calculate_area_normal():
    assert calculate_area(5, 4) == 20

def test_calculate_area_zero():
    assert calculate_area(0, 10) == 0

def test_calculate_area_negative():
    with pytest.raises(ValueError):
        calculate_area(-5, 4)

def test_calculate_force_normal():
    assert calculate_force(10, 9.8) == 98.0

def test_calculate_force_zero():
    assert calculate_force(0, 9.8) == 0


def test_valid_section_true():
    assert is_valid_section("I") is True

def test_valid_section_false():
    assert is_valid_section("X") is False
