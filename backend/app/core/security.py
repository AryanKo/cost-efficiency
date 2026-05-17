"""
Security utilities.

This module provides request validation and input sanitization.
Authentication is NOT implemented per blueprint NON-GOALS.
"""

import math


def validate_numeric_input(value: float) -> bool:
    """
    Reject NaN, infinity, and negative numbers.
    Returns True if valid, False otherwise.
    """
    if value is None:
        return False
    if math.isnan(value) or math.isinf(value):
        return False
    if value < 0:
        return False
    return True
