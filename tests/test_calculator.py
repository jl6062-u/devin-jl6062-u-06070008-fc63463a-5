"""Tests for calculator module."""

import pytest

from src.calculator import (
    add,
    divide,
    factorial,
    gcd,
    lcm,
    mean,
    median,
    multiply,
    power,
    subtract,
)


class TestBasicArithmetic:
    def test_add(self):
        assert add(2, 3) == 5

    def test_add_floats(self):
        assert add(1.5, 2.5) == 4.0

    def test_add_negative(self):
        assert add(-1, -2) == -3

    def test_subtract(self):
        assert subtract(10, 4) == 6

    def test_subtract_negative_result(self):
        assert subtract(3, 10) == -7

    def test_multiply(self):
        assert multiply(3, 4) == 12

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0

    def test_divide(self):
        assert divide(10, 2) == 5.0

    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)

    def test_divide_float_result(self):
        assert divide(7, 2) == 3.5


class TestPower:
    def test_basic(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5


class TestFactorial:
    def test_basic(self):
        assert factorial(5) == 120

    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_non_integer(self):
        with pytest.raises(ValueError):
            factorial(3.5)  # type: ignore[arg-type]


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert mean([42]) == 42.0

    def test_floats(self):
        assert mean([1.0, 2.0, 3.0]) == 2.0

    def test_empty(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2.0

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([5]) == 5.0

    def test_empty(self):
        with pytest.raises(ValueError, match="empty"):
            median([])


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_with_zero(self):
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4

    def test_non_integer(self):
        with pytest.raises(TypeError):
            gcd(3.5, 2)  # type: ignore[arg-type]


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_same_number(self):
        assert lcm(5, 5) == 5

    def test_both_zero(self):
        assert lcm(0, 0) == 0
