
from batch_calculator import process_calculation


def test_addition():
    assert process_calculation("add", "10", "8") == ("OK", 18 , "")


def test_subtraction_two_negatives():
    assert process_calculation("subtract", "-2", "-3") == ("OK", 1, "")


def test_multiplication():
    assert process_calculation("multiply", "5", "3") == ("OK", 15, "")


def test_division():
    assert process_calculation("divide", "21", "7") == ("OK", 3, "")


def test_unknown_operation():
    assert process_calculation("square root", "2", "763") == (
        "ERROR", "", "UNKNOWN_OPERATION"
    )


def test_invalid_number():
    assert process_calculation("add", "#", "3") == (
        "ERROR", "", "INVALID_NUMBER"
    )


def test_division_by_zero():
    assert process_calculation("divide", "99", "0") == (
        "ERROR", "", "DIVISION_BY_ZERO"
    )


def test_whitespace():
    assert process_calculation("add", " -8  ", " 78 ") == ("OK", 70, "")

