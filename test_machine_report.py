import pytest
from machine_report import calculate_defect_rate, find_highest_defect_rate, calculate_totals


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


def test_calculate_totals_normal_list():
    machines = [
        {"Machine": 1, "Parts produced": 200, "Defective parts": 20},
        {"Machine": 2, "Parts produced": 230, "Defective parts": 12},
        {"Machine": 3, "Parts produced": 270, "Defective parts": 40},
    ]
    total_parts, total_defective_parts = calculate_totals(machines)
    assert total_parts == 700
    assert total_defective_parts == 72


def test_calculate_totals_empty_list():
    machines = []
    total_parts, total_defective_parts = calculate_totals(machines)
    assert total_parts == 0
    assert total_defective_parts == 0


def test_calculate_totals_with_idle_machine():
    machines = [
        {"Machine": 1, "Parts produced": 0, "Defective parts": 0},
        {"Machine": 2, "Parts produced": 100, "Defective parts": 5},
    ]
    total_parts, total_defective_parts = calculate_totals(machines)
    assert total_parts == 100
    assert total_defective_parts == 5