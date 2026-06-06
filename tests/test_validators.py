"""Tests for validators module."""

from src.validators import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_date_string,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    validate_range,
)


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("test@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("testexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("test@") is False

    def test_invalid_no_tld(self):
        assert is_valid_email("test@example") is False


class TestIsValidUrl:
    def test_http(self):
        assert is_valid_url("http://example.com") is True

    def test_https(self):
        assert is_valid_url("https://example.com") is True

    def test_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_invalid_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False


class TestIsValidIpv4:
    def test_valid(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_valid_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_valid_max(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_invalid_too_many_octets(self):
        assert is_valid_ipv4("1.2.3.4.5") is False

    def test_invalid_too_few_octets(self):
        assert is_valid_ipv4("1.2.3") is False

    def test_invalid_out_of_range(self):
        assert is_valid_ipv4("256.1.1.1") is False

    def test_invalid_leading_zero(self):
        assert is_valid_ipv4("01.1.1.1") is False

    def test_invalid_non_numeric(self):
        assert is_valid_ipv4("a.b.c.d") is False


class TestIsValidPhone:
    def test_valid_simple(self):
        assert is_valid_phone("1234567890") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+1-234-567-8901") is True

    def test_valid_with_parens(self):
        assert is_valid_phone("(123) 456-7890") is True

    def test_too_short(self):
        assert is_valid_phone("123456") is False

    def test_too_long(self):
        assert is_valid_phone("1234567890123456") is False


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_no_uppercase(self):
        assert is_strong_password("str0ng!pass") is False

    def test_no_lowercase(self):
        assert is_strong_password("STR0NG!PASS") is False

    def test_no_digit(self):
        assert is_strong_password("Strong!Pass") is False

    def test_no_special(self):
        assert is_strong_password("Str0ngPass1") is False

    def test_too_short(self):
        assert is_strong_password("S1!a") is False

    def test_custom_min_length(self):
        assert is_strong_password("S1!a", min_length=4) is True


class TestIsValidHexColor:
    def test_valid_six_digit(self):
        assert is_valid_hex_color("#ff00aa") is True

    def test_valid_three_digit(self):
        assert is_valid_hex_color("#f0a") is True

    def test_valid_uppercase(self):
        assert is_valid_hex_color("#FF00AA") is True

    def test_invalid_no_hash(self):
        assert is_valid_hex_color("ff00aa") is False

    def test_invalid_wrong_length(self):
        assert is_valid_hex_color("#ff00a") is False


class TestIsValidCreditCard:
    def test_valid_visa(self):
        # 4111 1111 1111 1111 is a well-known test number
        assert is_valid_credit_card("4111111111111111") is True

    def test_valid_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_number(self):
        assert is_valid_credit_card("1234567890123456") is False

    def test_too_short(self):
        assert is_valid_credit_card("123456") is False

    def test_non_numeric(self):
        assert is_valid_credit_card("abcdefghijklm") is False


class TestValidateRange:
    def test_in_range(self):
        assert validate_range(5, min_val=0, max_val=10) is True

    def test_below_min(self):
        assert validate_range(-1, min_val=0) is False

    def test_above_max(self):
        assert validate_range(11, max_val=10) is False

    def test_no_bounds(self):
        assert validate_range(999) is True

    def test_at_boundary(self):
        assert validate_range(0, min_val=0, max_val=10) is True
        assert validate_range(10, min_val=0, max_val=10) is True


class TestIsValidDateString:
    def test_valid(self):
        assert is_valid_date_string("2024-01-15") is True

    def test_leap_year(self):
        assert is_valid_date_string("2024-02-29") is True

    def test_non_leap_year(self):
        assert is_valid_date_string("2023-02-29") is False

    def test_invalid_month(self):
        assert is_valid_date_string("2024-13-01") is False

    def test_invalid_day(self):
        assert is_valid_date_string("2024-01-32") is False

    def test_invalid_format(self):
        assert is_valid_date_string("01-15-2024") is False

    def test_century_leap_year(self):
        assert is_valid_date_string("2000-02-29") is True  # div by 400
        assert is_valid_date_string("1900-02-29") is False  # div by 100 not 400
