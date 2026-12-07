"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    
"""
Batch calculator coursework.

Processes calculations using the supplied calculator functions.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation."""

    # Check whether the operation is valid
    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide
    }

    if operation not in operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    # Convert inputs into numbers
    try:
        a = float(a_text.strip())
        b = float(b_text.strip())
    except (ValueError, AttributeError):
        return ("ERROR", "", "INVALID_NUMBER")

    # Check for division by zero
    if operation == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    # Perform the calculation
    result = operations[operation](a, b)

    return ("OK", result, "")









    raise NotImplementedError("Complete process_calculation for the coursework")
