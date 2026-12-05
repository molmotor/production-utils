import pytest
from machine_report import calculate_defect_rate, find_highest_defect_rate


def test_defect_rate_normal():
    assert calculate_defect_rate(200, 10) == 5.0


def test_defect_rate_zero_defects():
    assert calculate_defect_rate(200, 0) == 0.0


def test_defect_rate_all_defective():
    assert calculate_defect_rate(200, 200) == 100.0


def test_defect_rate_not_clean_division():
    assert calculate_defect_rate(3, 1) == pytest.approx(33.3333333)


def test_highest_not_beaten():
    rate, machine = find_highest_defect_rate(8.0, 12.5, 2, 5)
    assert rate == 12.5
    assert machine == 2


def test_highest_beaten():
    rate, machine = find_highest_defect_rate(15.0, 10.0, 3, 4)
    assert rate == 15.0
    assert machine == 4


def test_highest_tie_keeps_first_machine():
    rate, machine = find_highest_defect_rate(10.0, 10.0, 3, 4)
    assert rate == 10.0
    assert machine == 3